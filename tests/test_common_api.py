# Copyright 2023 Simone Chemelli and contributors
# SPDX-License-Identifier: Apache-2.0

"""Tests for shared Comelit API code paths."""

from __future__ import annotations

from http import HTTPStatus
from http.cookies import SimpleCookie
from typing import TYPE_CHECKING, Any
from unittest.mock import AsyncMock, Mock

import meteorjson
import pytest
from aiohttp import ClientConnectorError, ContentTypeError, RequestInfo
from multidict import CIMultiDict, CIMultiDictProxy
from yarl import URL

from aiocomelit.api import ComelitVedoAreaObject, ComelitVedoZoneObject
from aiocomelit.const import (
    BRIDGE,
    SLEEP_AFTER_VEDO_LOGIN,
    VEDO,
    AlarmAreaState,
    AlarmZoneState,
)
from aiocomelit.devices.bridge import ComeliteSerialBridgeApi
from aiocomelit.devices.vedo import ComelitVedoApi
from aiocomelit.exceptions import (
    CannotAuthenticate,
    CannotConnect,
    CannotRetrieveData,
    DeviceStorageFailureError,
)
from tests.conftest import (
    call_private_async,
    get_private_attr,
    set_private_attr,
    setup_api,
)

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable

    from aiohttp import ClientSession

    GetPageResultMethod = Callable[..., Awaitable[tuple[int, dict[str, Any]]]]
    PostPageResultMethod = Callable[..., Awaitable[tuple[int, SimpleCookie]]]
    CheckLoggedInMethod = Callable[[str], Awaitable[bool]]
    IsSessionActiveMethod = Callable[[], Awaitable[bool]]
    SleepMethod = Callable[[float], Awaitable[None]]
    LoginMethod = Callable[[dict[str, Any], str], Awaitable[bool]]
    TranslateZoneMethod = Callable[[ComelitVedoZoneObject], Awaitable[AlarmZoneState]]
    TranslateAreaMethod = Callable[[ComelitVedoAreaObject], Awaitable[AlarmAreaState]]
    CreateAreaMethod = Callable[
        [dict[str, Any], dict[str, Any], int], Awaitable[ComelitVedoAreaObject]
    ]
    CreateZoneMethod = Callable[
        [dict[str, Any], dict[str, Any], int], Awaitable[ComelitVedoZoneObject]
    ]
    AsyncGetPageDataMethod = Callable[
        [str, str, str | int | None], Awaitable[tuple[bool, dict[str, Any]]]
    ]


async def test_get_page_result_success(
    mock_session: ClientSession,
    mock_get_session: Callable[[int, dict[str, Any] | None], AsyncMock],
) -> None:
    """Test successful GET with JSON parsing."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    get_page_result: GetPageResultMethod = call_private_async(api, "_get_page_result")

    set_private_attr(api, "_session", mock_get_session(HTTPStatus.OK, {"ok": True}))

    status, data = await get_page_result("status.json")

    assert status == HTTPStatus.OK
    assert data == {"ok": True}

    # Test ignore_missing=True with 404 response
    mock_response = AsyncMock()
    mock_response.status = HTTPStatus.NOT_FOUND
    mock_response.text = AsyncMock(return_value="empty page")
    set_private_attr(
        api,
        "_session",
        AsyncMock(get=AsyncMock(return_value=mock_response)),
    )
    status, data = await get_page_result("index.shtml", ignore_missing=True)
    assert status == HTTPStatus.NOT_FOUND
    assert data == {"page": "empty page"}


async def test_get_page_result_no_json_reply(
    mock_session: ClientSession,
    mock_get_session: Callable[[int, dict[str, Any] | None], AsyncMock],
) -> None:
    """Test GET path that skips JSON parsing."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    get_page_result: GetPageResultMethod = call_private_async(api, "_get_page_result")

    set_private_attr(
        api,
        "_session",
        mock_get_session(HTTPStatus.OK, {"ignored": True}),
    )

    status, data = await get_page_result("empty.json", reply_json=False)

    assert status == HTTPStatus.OK
    assert data == {}


@pytest.mark.parametrize(
    ("exception_to_raise", "expected_exception"),
    [
        (TimeoutError(), CannotConnect),
        (ClientConnectorError(Mock(), OSError("boom")), CannotConnect),
        pytest.param(
            None,  # No exception, bad status code
            CannotRetrieveData,
            id="bad_status",
        ),
    ],
)
async def test_get_page_result_raises_on_connection_and_status_errors(
    mock_session: ClientSession,
    mock_get_session: Callable[[int, dict[str, Any] | None], AsyncMock],
    exception_to_raise: Exception | None,
    expected_exception: type[Exception],
) -> None:
    """Test GET error handling for connection failures and non-200 statuses."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    get_page_result: GetPageResultMethod = call_private_async(api, "_get_page_result")

    if exception_to_raise:
        set_private_attr(
            api,
            "_session",
            AsyncMock(get=AsyncMock(side_effect=exception_to_raise)),
        )
    else:
        set_private_attr(
            api,
            "_session",
            mock_get_session(HTTPStatus.INTERNAL_SERVER_ERROR, {}),
        )

    with pytest.raises(expected_exception):
        await get_page_result("status.json")


async def test_get_page_result_raises_on_json_parsing_errors(
    mock_session: ClientSession,
) -> None:
    """Test GET error handling for JSON parsing failures."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    get_page_result: GetPageResultMethod = call_private_async(api, "_get_page_result")

    # Test meteorjson parsing error
    set_private_attr(
        api,
        "_session",
        AsyncMock(
            get=AsyncMock(
                return_value=AsyncMock(
                    status=HTTPStatus.OK,
                    json=AsyncMock(
                        side_effect=meteorjson.JSONDecodeError("bad json", "{}", 0)
                    ),
                )
            )
        ),
    )
    with pytest.raises(DeviceStorageFailureError):
        await get_page_result("status.json")

    # Test ContentTypeError
    set_private_attr(
        api,
        "_session",
        AsyncMock(
            get=AsyncMock(
                return_value=AsyncMock(
                    status=HTTPStatus.OK,
                    json=AsyncMock(
                        side_effect=ContentTypeError(
                            request_info=RequestInfo(
                                url=URL("http://127.0.0.1"),
                                method="GET",
                                headers=CIMultiDictProxy(CIMultiDict()),
                                real_url=URL("http://127.0.0.1"),
                            ),
                            history=(),
                            message="wrong type",
                        )
                    ),
                )
            )
        ),
    )
    with pytest.raises(DeviceStorageFailureError):
        await get_page_result("status.json")


async def test_post_page_result_success_and_errors(
    mock_session: ClientSession,
) -> None:
    """Test POST happy-path and error handling."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    post_page_result: PostPageResultMethod = call_private_async(
        api, "_post_page_result"
    )

    # Test successful POST with cookies
    cookies = SimpleCookie()
    cookies["sid"] = "abc"
    mock_response = AsyncMock()
    mock_response.status = HTTPStatus.OK
    mock_response.cookies = cookies
    set_private_attr(
        api,
        "_session",
        AsyncMock(post=AsyncMock(return_value=mock_response)),
    )
    status, result = await post_page_result("login.cgi", {"dom": "1234"})
    assert status == HTTPStatus.OK
    assert "sid" in result

    # Test POST with TimeoutError
    set_private_attr(
        api,
        "_session",
        AsyncMock(post=AsyncMock(side_effect=TimeoutError())),
    )
    with pytest.raises(CannotConnect):
        await post_page_result("login.cgi", {})

    # Test POST with ClientConnectorError
    set_private_attr(
        api,
        "_session",
        AsyncMock(
            post=AsyncMock(side_effect=ClientConnectorError(Mock(), OSError("boom")))
        ),
    )
    with pytest.raises(CannotConnect):
        await post_page_result("login.cgi", {})

    # Test POST with bad status code
    mock_response = AsyncMock()
    mock_response.status = HTTPStatus.FORBIDDEN
    set_private_attr(
        api,
        "_session",
        AsyncMock(post=AsyncMock(return_value=mock_response)),
    )
    with pytest.raises(CannotRetrieveData):
        await post_page_result("login.cgi", {})

    # Test POST with ignore_missing=True and 404 response
    mock_response = AsyncMock()
    mock_response.status = HTTPStatus.NOT_FOUND
    set_private_attr(
        api,
        "_session",
        AsyncMock(post=AsyncMock(return_value=mock_response)),
    )
    status, result = await post_page_result("action.cgi", {}, ignore_missing=True)
    assert status == HTTPStatus.NOT_FOUND
    assert result == SimpleCookie()


async def test_session_state_and_logout(
    mock_session: ClientSession,
) -> None:
    """Test session state and logout behavior."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    is_session_active: IsSessionActiveMethod = call_private_async(
        api, "_is_session_active"
    )

    assert await is_session_active() is True

    # Mock the cookie jar for tracking clear() calls
    mock_cookie_jar = Mock()
    mock_cookie_jar.clear = Mock()

    mock_session_obj = AsyncMock(
        cookie_jar=mock_cookie_jar,
        closed=False,
    )
    set_private_attr(api, "_session", mock_session_obj)
    set_private_attr(
        api,
        "_post_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, SimpleCookie())),
    )

    await api.logout()
    mock_cookie_jar.clear.assert_called_once()

    # Test logout when session is already closed
    set_private_attr(
        api,
        "_session",
        AsyncMock(closed=True),
    )
    await api.logout()


async def test_check_logged_in_bridge_and_vedo(mock_session: ClientSession) -> None:
    """Test login-state parsing for bridge and vedo."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    check_logged_in: CheckLoggedInMethod = call_private_async(api, "_check_logged_in")

    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, {"domus": "111111111111"})),
    )
    assert await check_logged_in(BRIDGE) is True

    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, {"logged": 1})),
    )
    assert await check_logged_in(VEDO) is True


async def test_sleep_between_call(mock_session: ClientSession) -> None:
    """Test sleep helper delegates to asyncio.sleep."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    sleep_between_call: SleepMethod = call_private_async(api, "_sleep_between_call")
    sleep_mock = AsyncMock()
    with pytest.MonkeyPatch.context() as patcher:
        patcher.setattr("aiocomelit.api.asyncio.sleep", sleep_mock)
        await sleep_between_call(0.01)
    sleep_mock.assert_awaited_once_with(0.01)


async def test_login_happy_path_and_failure(mock_session: ClientSession) -> None:
    """Test internal login success and failure paths."""
    api = setup_api(ComeliteSerialBridgeApi, "127.0.0.1", 80, "1234", mock_session)
    login_internal: LoginMethod = call_private_async(api, "_login")

    post_mock = AsyncMock()
    set_private_attr(api, "_check_logged_in", AsyncMock(side_effect=[True]))
    set_private_attr(api, "_post_page_result", post_mock)
    assert await login_internal({"dom": "1234"}, BRIDGE) is True
    post_mock.assert_not_awaited()

    set_private_attr(api, "_check_logged_in", AsyncMock(side_effect=[False]))
    set_private_attr(
        api,
        "_post_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, SimpleCookie())),
    )
    with pytest.raises(CannotAuthenticate):
        await login_internal({"dom": "1234"}, BRIDGE)

    cookies = SimpleCookie()
    cookies["sid"] = "ok"
    set_private_attr(api, "_check_logged_in", AsyncMock(side_effect=[False, False]))
    set_private_attr(
        api,
        "_post_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, cookies)),
    )
    assert await login_internal({"dom": "1234"}, BRIDGE) is False


@pytest.mark.parametrize(
    ("new_firmware", "login_data"),
    [
        (True, {"page": "<html> www.comelitgroup.com </html>"}),
        (False, {}),
    ],
)
async def test_login_vedo_firmwares(
    mock_session: ClientSession, new_firmware: bool, login_data: dict[str, str]
) -> None:
    """Test VEDO login waits for firmware processing before follow-up checks."""
    api = setup_api(ComelitVedoApi, "127.0.0.1", 80, "9999", mock_session)
    login_internal: LoginMethod = call_private_async(api, "_login")

    cookies = SimpleCookie()
    cookies["sid"] = "ok"
    sleep_mock = AsyncMock()

    set_private_attr(api, "_check_logged_in", AsyncMock(side_effect=[False, True]))
    set_private_attr(
        api,
        "_post_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, cookies)),
    )
    set_private_attr(api, "_sleep_between_call", sleep_mock)
    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(return_value=(HTTPStatus.NOT_FOUND, login_data)),
    )

    assert await login_internal({"code": "9999"}, VEDO) is True
    sleep_mock.assert_awaited_once_with(SLEEP_AFTER_VEDO_LOGIN)
    assert get_private_attr(api, "_is_new_firmware") is new_firmware


@pytest.mark.parametrize(
    ("zone_status", "expected"),
    [
        (2, AlarmZoneState.ALARM),
        (1, AlarmZoneState.OPEN),
        (4, AlarmZoneState.FAULTY),
        (8, AlarmZoneState.SABOTATED),
        (32, AlarmZoneState.ARMED),
        (128, AlarmZoneState.EXCLUDED),
        (256, AlarmZoneState.ISOLATED),
        (512, AlarmZoneState.UNAVAILABLE),
        (32768, AlarmZoneState.INHIBITED),
        (0, AlarmZoneState.REST),
        (99999, AlarmZoneState.ALARM),
    ],
)
async def test_translate_zone_status(
    mock_session: ClientSession,
    zone_status: int,
    expected: AlarmZoneState,
) -> None:
    """Test zone status translations."""
    api = setup_api(ComelitVedoApi, "127.0.0.1", 80, "9999", mock_session)
    translate_zone_status: TranslateZoneMethod = call_private_async(
        api, "_translate_zone_status"
    )
    zone = ComelitVedoZoneObject(
        index=0,
        name="Zone",
        status_api=f"{zone_status:04x}",
        status=zone_status,
        human_status=AlarmZoneState.UNKNOWN,
    )

    assert await translate_zone_status(zone) == expected


@pytest.mark.parametrize(
    ("area_updates", "expected"),
    [
        ({"out_time": True}, AlarmAreaState.EXIT_DELAY),
        ({"in_time": True}, AlarmAreaState.ENTRY_DELAY),
        ({"sabotage": True}, AlarmAreaState.SABOTAGE),
        ({"alarm": True, "armed": 1}, AlarmAreaState.TRIGGERED),
        ({"armed": 1}, AlarmAreaState.ARMED),
        ({"ready": True}, AlarmAreaState.DISARMED),
        ({}, AlarmAreaState.DISARMED),
    ],
)
async def test_translate_area_status(
    mock_session: ClientSession,
    area_updates: dict[str, bool | int],
    expected: AlarmAreaState,
) -> None:
    """Test area status translations."""
    api = setup_api(ComelitVedoApi, "127.0.0.1", 80, "9999", mock_session)
    translate_area_status: TranslateAreaMethod = call_private_async(
        api, "_translate_area_status"
    )
    area = ComelitVedoAreaObject(
        index=0,
        name="Area",
        p1=False,
        p2=False,
        ready=False,
        armed=0,
        alarm=False,
        alarm_memory=False,
        sabotage=False,
        anomaly=False,
        in_time=False,
        out_time=False,
        human_status=AlarmAreaState.UNKNOWN,
    )
    for key, value in area_updates.items():
        setattr(area, key, value)

    assert await translate_area_status(area) == expected


async def test_create_area_and_zone_objects(mock_session: ClientSession) -> None:
    """Test creation of area and zone objects."""
    api = setup_api(ComelitVedoApi, "127.0.0.1", 80, "9999", mock_session)
    create_area_object: CreateAreaMethod = call_private_async(
        api, "_create_area_object"
    )
    create_zone_object: CreateZoneMethod = call_private_async(
        api, "_create_zone_object"
    )

    area = await create_area_object(
        {
            "description": ["Perimeter"],
            "p1_pres": [False],
            "p2_pres": [True],
        },
        {
            "ready": [True],
            "armed": [0],
            "alarm": [False],
            "alarm_memory": [False],
            "sabotage": [False],
            "anomaly": [False],
            "in_time": [False],
            "out_time": [False],
        },
        0,
    )
    assert area.name == "Perimeter"
    assert area.human_status == AlarmAreaState.DISARMED

    zone = await create_zone_object(
        {"description": ["Front Door"]},
        {"status": "0020"},
        0,
    )
    assert zone.status == int("0x20", 16)
    assert zone.human_status == AlarmZoneState.ARMED


async def test_async_get_page_data_present_check(mock_session: ClientSession) -> None:
    """Test async page data helper present-check behavior."""
    api = setup_api(ComelitVedoApi, "127.0.0.1", 80, "9999", mock_session)
    async_get_page_data: AsyncGetPageDataMethod = call_private_async(
        api, "_async_get_page_data"
    )
    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(
            return_value=(
                HTTPStatus.OK,
                {
                    "logged": 1,
                    "present": [1, 0],
                },
            )
        ),
    )

    reply_status, _ = await async_get_page_data(
        "AREA description",
        "/user/area_desc.json",
        1,
    )
    assert reply_status is True

    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(
            return_value=(
                HTTPStatus.OK,
                {
                    "logged": 1,
                    "present": [0, 0],
                },
            )
        ),
    )
    reply_status, _ = await async_get_page_data(
        "AREA description",
        "/user/area_desc.json",
        1,
    )
    assert reply_status is False

    set_private_attr(
        api,
        "_get_page_result",
        AsyncMock(return_value=(HTTPStatus.OK, {"logged": 1, "ready": [1]})),
    )
    reply_status, _ = await async_get_page_data(
        "AREA statistics",
        "/user/area_stat.json",
        None,
    )
    assert reply_status is True


@pytest.mark.parametrize(
    "host",
    [
        pytest.param("2001:db8::1", id="unbracketed"),
        pytest.param("[2001:db8::1]", id="bracketed"),
    ],
)
async def test_base_url_ipv6(mock_session: ClientSession, host: str) -> None:
    """An IPv6 host is accepted with or without brackets."""
    api = setup_api(ComeliteSerialBridgeApi, host, 8080, "1234", mock_session)

    assert str(api.base_url) == "http://[2001:db8::1]:8080"
