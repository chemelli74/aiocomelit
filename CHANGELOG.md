# Changelog

## v3.0.4 (2026-12-31)

### Bug fixes

- Update dependency @commitlint/config-conventional to ^21.3.0 ([`c32c976`](https://github.com/chemelli74/aiocomelit/commit/c32c976fef8b4d2936b53e258a81fb09cad2ab57))


### Build system

- Bump npm ranges along with the lock file ([`948f9b9`](https://github.com/chemelli74/aiocomelit/commit/948f9b9f3f37f045406b603f9b7b9e99e0d11ff0))
- Keep devcontainer-lock.json up to date ([`3196542`](https://github.com/chemelli74/aiocomelit/commit/319654213107eb94750e4693a8f0e8de14705146))
- Add lower bounds to all dependencies ([`136daed`](https://github.com/chemelli74/aiocomelit/commit/136daed39059e41f484907b1eb0ec111135bd14b))


## v3.0.3 (2026-12-11)

### Bug fixes

- Replace orjson with meteorjson ([`6e19994`](https://github.com/chemelli74/aiocomelit/commit/6e19994920a7c1fe261959df03e174112ed744e7))


### Build system

- Anchor the uv version lookup in pyproject.toml ([`1f14445`](https://github.com/chemelli74/aiocomelit/commit/1f14445da131387a2d2ab99f8a66a5a5552f199f))
- Make cleanup scripts safer to run ([`fe492a9`](https://github.com/chemelli74/aiocomelit/commit/fe492a9cc3448adad049c7cc600d2e0c7e54f664))
- Stop grouping python dependency bumps ([`1670297`](https://github.com/chemelli74/aiocomelit/commit/1670297175dd10b7b1c966d789b2d4ca635a54f0))
- Set minimum versions for unversioned dependencies ([`7d69159`](https://github.com/chemelli74/aiocomelit/commit/7d6915960bc6e40e487dc5ef8130248d666c7435))


## v3.0.2 (2026-11-02)

### Bug fixes

- Accept bracketed ipv6 hosts ([`391ce6a`](https://github.com/chemelli74/aiocomelit/commit/391ce6a38cd01343d4ae64e4add7db37ce4a7b8f))


### Build system

- Target python 3.12 in pyupgrade ([`38c52ec`](https://github.com/chemelli74/aiocomelit/commit/38c52ec22f7e3e277fe9cd4282365603a684441f))
- Stop bumping the python minor/major version ([`af0754d`](https://github.com/chemelli74/aiocomelit/commit/af0754d0a5b5144403f82dbb36321a78b1da4d15))


## v3.0.1 (2026-10-18)

### Bug fixes

- Update python dependencies ([`1e40a64`](https://github.com/chemelli74/aiocomelit/commit/1e40a64827516c6ceb2db4db3d94e873b0cf58b9))


### Build system

- Update devcontainer, vscode and renovate ([`e73ae6b`](https://github.com/chemelli74/aiocomelit/commit/e73ae6b50061a2c93159421c241b7f450a9c12f0))
- Always use the repository .venv for uv ([`99da2d0`](https://github.com/chemelli74/aiocomelit/commit/99da2d0e46ac011110fc76e883ccb46c91576699))
- Bump multidict from 6.7.1 to 6.9.1 in the uv group across 1 directory ([`992cd96`](https://github.com/chemelli74/aiocomelit/commit/992cd9640913b7174b25347519899fd2820ac8dc))
- Move coverage config to pyproject ([`caa396e`](https://github.com/chemelli74/aiocomelit/commit/caa396e05da36334e245f3d8dd988a1ae76bbf42))
- Pin mypy hook deps for local and ci alignment ([`0126ea7`](https://github.com/chemelli74/aiocomelit/commit/0126ea7363b7108227a90c92df580f9474392b15))
- Exclude only fixture folders from codespell ([`12d2334`](https://github.com/chemelli74/aiocomelit/commit/12d2334808d152b896b6634d1ae3926142fae3d6))
- Remove unused ruff ignores ([`672278d`](https://github.com/chemelli74/aiocomelit/commit/672278d39b54613494d75a3f89c19afda611af32))
- Allow orjson extension in pylint ([`cb93674`](https://github.com/chemelli74/aiocomelit/commit/cb93674cccf7df66b049a676bcf7aeff2d7cc323))
- Enable coverage collection in pytest ([`70cce26`](https://github.com/chemelli74/aiocomelit/commit/70cce26404a35f1d84169c723d154adf908f58c7))
- Replace unmaintained labels tool ([`c3fc91c`](https://github.com/chemelli74/aiocomelit/commit/c3fc91c018f5aae8076298d2f30c746889981d03))
- Bump anyio from 4.14.1 to 4.14.2 in the uv group across 1 directory ([`4e67db5`](https://github.com/chemelli74/aiocomelit/commit/4e67db511edb0f48c9c125da7968f88824cc53f5))


## v3.0.0 (2026-09-14)

### Refactoring

- Split api.py into common base and per-device modules ([`574951f`](https://github.com/chemelli74/aiocomelit/commit/574951f298050db1378d5ea99833ab8d3d9ec130))


## v2.0.8 (2026-09-14)

### Bug fixes

- Release bridge semaphore on climate/humidity command failure ([`1b45dcb`](https://github.com/chemelli74/aiocomelit/commit/1b45dcbf85930fcd7093f10c0f06f33954789f41))


### Build system

- Tweaks ([`aa471ab`](https://github.com/chemelli74/aiocomelit/commit/aa471abcc59870a041c76999b83ec367dd3c8ef3))
- Force lf ([`cba0bf3`](https://github.com/chemelli74/aiocomelit/commit/cba0bf394ebf411f9c495ba646ead1939dfad190))
- Fix ruff configuration ([`1b2f443`](https://github.com/chemelli74/aiocomelit/commit/1b2f4430c6ddfbaa547cc3030372483b6b3fe6fe))
- Improve update system ([`7c8cec4`](https://github.com/chemelli74/aiocomelit/commit/7c8cec4417500c3f5546788af0c3a470a2584398))


### Testing

- Add copyright notice ([`16fed5a`](https://github.com/chemelli74/aiocomelit/commit/16fed5a06ad71d4122d99b49beff4ffa71d809a4))


## v2.0.7 (2026-06-18)

### Bug fixes

- Handle new vedo firmware versions ([`e90ad06`](https://github.com/chemelli74/aiocomelit/commit/e90ad067e0d1f56c58da615638e5bb5376f99851))


### Refactoring

- Return post status ([`8e4bbdf`](https://github.com/chemelli74/aiocomelit/commit/8e4bbdf5eb0c58c4cea29568fd39ca6070192cd5))


## v2.0.6 (2026-06-15)

### Bug fixes

- Var type & url path ([`7aaa952`](https://github.com/chemelli74/aiocomelit/commit/7aaa95227235afb77e2e8041cf00580183677d3a))


### Testing

- Improve library_test.py script ([`f0a924b`](https://github.com/chemelli74/aiocomelit/commit/f0a924b73dec0c682a0860dda13be55f54247b7a))


## v2.0.5 (2026-06-10)

### Bug fixes

- Improve url formatting with queries ([`45fa22c`](https://github.com/chemelli74/aiocomelit/commit/45fa22ccf1d403c6abb61bc8061a344dd75f8e30))


### Testing

- Allow to skip vedo login in library_test.py ([`cc947e2`](https://github.com/chemelli74/aiocomelit/commit/cc947e2e747b33be25d40a037fdb38fcc347d3c8))
- Allow to skip the bridge tests in library_test.py ([`3e8259a`](https://github.com/chemelli74/aiocomelit/commit/3e8259a253fe5880d0508dba22fd72251d45b024))
- 100% coverage ([`ddc56b1`](https://github.com/chemelli74/aiocomelit/commit/ddc56b1bbac9efa9c40c4df326aff3167eb22ee7))


## v2.0.4 (2026-05-09)

### Bug fixes

- Update dependency @commitlint/config-conventional to v21 ([`bae1a92`](https://github.com/chemelli74/aiocomelit/commit/bae1a92cafa2787cd098122635309b56800d2c44))


## v2.0.3 (2026-04-27)

### Bug fixes

- Manages sd card breakage ([`9d862d3`](https://github.com/chemelli74/aiocomelit/commit/9d862d3d618cd093a63db7831ca980c84eadac32))


### Build system

- Fix uv upgrade ([`5596707`](https://github.com/chemelli74/aiocomelit/commit/5596707fa555eaed1ef0ba7c45eb1c66a821fcfa))
- Auto-update uv.lock ([`3a2c032`](https://github.com/chemelli74/aiocomelit/commit/3a2c03295255591a294ead4ed71fc611f3ead4fd))
- Allow uv updated in pyproject.toml ([`58bf395`](https://github.com/chemelli74/aiocomelit/commit/58bf395467cb91e89c78411587c2bd19486cbd52))
- Make ci more deterministic ([`994ab46`](https://github.com/chemelli74/aiocomelit/commit/994ab46ec35bf903b6e06234d29f341b3b5e043e))
- Fix renovate syntax ([`e655889`](https://github.com/chemelli74/aiocomelit/commit/e655889dc366eb2ecfbdad768c4827cdddfd4ba3))


## v2.0.2 (2026-04-04)

### Bug fixes

- Pipx not available in the python-semantic-release runner ([`6c19a4f`](https://github.com/chemelli74/aiocomelit/commit/6c19a4fec5ad5c53049d2c18c86b77d80213cccb))
- Allow overwriting of the anomaly state ([`fcf8eaa`](https://github.com/chemelli74/aiocomelit/commit/fcf8eaa675fb5fa141d1613c0c309f5cd415d0d0))


### Build system

- Modernize development environment ([`e1b7e15`](https://github.com/chemelli74/aiocomelit/commit/e1b7e15efd00ebca2b91d2b102a2f02bbcf339fc))


### Testing

- Move fixture to tests ([`2154bcd`](https://github.com/chemelli74/aiocomelit/commit/2154bcdf78c465aef91ff754338661380eadc7f7))


## v2.0.1 (2026-03-15)

### Bug fixes

- Alarm set for serial bridge ([`5cf957b`](https://github.com/chemelli74/aiocomelit/commit/5cf957b9972b0ca292c0f637f8442fe1fa9b858a))


### Build system

- Improve and cleanup ([`a9b824b`](https://github.com/chemelli74/aiocomelit/commit/a9b824b0906beaf23a2a662c073b33b4955c9e18))


### Testing

- Save fixtures ([`f9d2da5`](https://github.com/chemelli74/aiocomelit/commit/f9d2da5f5198d0689a5aaa98948eebdd7cd6d42c))


## v2.0.0 (2025-12-02)

### Refactoring

- Align alarm data structure ([`17572b6`](https://github.com/chemelli74/aiocomelit/commit/17572b6d55a15f691f06373125cf0f2a42c58e06))


## v1.1.2 (2025-10-13)

### Bug fixes

- Revert strict login check ([`bf5cd1d`](https://github.com/chemelli74/aiocomelit/commit/bf5cd1d83c970c4cd6f6a6ea5de5df329c38c9bf))


### Testing

- Improving library_test.py script ([`580e615`](https://github.com/chemelli74/aiocomelit/commit/580e61596389da2a8fbc7aae61c6afac63f6b3cd))


### Refactoring

- File format ([`c3045ad`](https://github.com/chemelli74/aiocomelit/commit/c3045ad9e4fae385fa09351409f6e34b42f1f895))


### Build system

- Fix semantic-release verbosity ([`4bd6f58`](https://github.com/chemelli74/aiocomelit/commit/4bd6f589f5f71646ff399cb9049d0045619cd18c))
- Update syntax for semantic-release v10 ([`069b064`](https://github.com/chemelli74/aiocomelit/commit/069b0643a3daf9712d6798bdff56b1fc42eb0791))


## v1.1.1 (2025-10-06)

### Bug fixes

- Improve logged in check ([`d92ec73`](https://github.com/chemelli74/aiocomelit/commit/d92ec73125678e11533a717ee481479a25f23671))


### Refactoring

- Pin as string ([`87f7629`](https://github.com/chemelli74/aiocomelit/commit/87f762914e6d88277f38d6aaab235091541c24f3))


## v1.1.0 (2025-08-13)

### Features

- Remove close() method ([`f8a0255`](https://github.com/chemelli74/aiocomelit/commit/f8a025543926ef851e3c37e95b363e150fbc3b9d))


### Testing

- Remove wrong default for store_true ([`257e77c`](https://github.com/chemelli74/aiocomelit/commit/257e77cc26c422e8630609c689bd16eac4993ae9))


### Build system

- Update pyproject ([`cbea0a5`](https://github.com/chemelli74/aiocomelit/commit/cbea0a59c8eef121ae189bfaaa74d254a90244cd))
- Mypy and pyproject ([`180f80e`](https://github.com/chemelli74/aiocomelit/commit/180f80ecffc5c0e387a7c5972c2eb8bf147da1b3))


### Documentation

- Contrib-readme-action has updated readme ([`3832342`](https://github.com/chemelli74/aiocomelit/commit/3832342cd9d15ed772f8abc36e976889b43b30e8))


### Refactoring

- Improve dev container settings ([`247dbbc`](https://github.com/chemelli74/aiocomelit/commit/247dbbc8489c34dd9cab52ca1dc1d16a09f0cf3b))
- Update pyproject.toml ([`10b95b3`](https://github.com/chemelli74/aiocomelit/commit/10b95b3a2bbcb020918f4830bab0c6b55d1468fe))
- Optimize performances (aiohttp timeout) ([`1328002`](https://github.com/chemelli74/aiocomelit/commit/132800280ae461d71e0d2c384d2284cab7fa9a20))


## v1.0.0 (2025-05-26)

## v0.12.3 (2025-05-19)

### Bug fixes

- Not all modules installed ([`304aaf3`](https://github.com/chemelli74/aiocomelit/commit/304aaf3440f47e5a0de614ec8c704301714ef3a2))


### Refactoring

- Improve typing ([`0cedce6`](https://github.com/chemelli74/aiocomelit/commit/0cedce63889d4c76c44b8b15c11b762636955d18))


## v0.12.2 (2025-05-18)

### Bug fixes

- Handle old bridges that respond with empty data - follow up of #266 ([`5dba87f`](https://github.com/chemelli74/aiocomelit/commit/5dba87fff79059a98312f63ecd9b53c9ee1c4ead))


### Refactoring

- Improve logging ([`7343e96`](https://github.com/chemelli74/aiocomelit/commit/7343e9645a4e0375d460d0d1e8e6d237b89dba54))
- Make host internal ([`a4c0d6e`](https://github.com/chemelli74/aiocomelit/commit/a4c0d6e7047a377ebec8cb953db5f8fccfdd9bd0))
- Align timeout type to latest aiohttp ([`403d9f7`](https://github.com/chemelli74/aiocomelit/commit/403d9f7e2a1b10b1739433b6d649ce6aa9e72567))


## v0.12.1 (2025-05-11)

### Bug fixes

- Handle old bridges that respond with empty data ([`5cfdf5b`](https://github.com/chemelli74/aiocomelit/commit/5cfdf5b4cdf56fff43d01426d9acc28eddc8aefc))


## v0.12.0 (2025-04-24)

### Features

- Pass clientsession(aiohttp) as parameter ([`42e2c29`](https://github.com/chemelli74/aiocomelit/commit/42e2c297c7e601455278b5cedc486d2383ab9491))


### Build system

- Improve environment ([`8913356`](https://github.com/chemelli74/aiocomelit/commit/8913356dcd8424860b9e9732b449e9d8f418e277))


## v0.11.3 (2025-03-25)

### Bug fixes

- Typing for armed (comelitvedoareaobject) ([`e0935d2`](https://github.com/chemelli74/aiocomelit/commit/e0935d203278f22357ea29ff115bbc6a2cda09cc))


## v0.11.2 (2025-03-03)

### Bug fixes

- Get_all_areas_and_zones return type ([`3a1e112`](https://github.com/chemelli74/aiocomelit/commit/3a1e1128d4110a7430147cfa3129f59d0f90014d))


## v0.11.1 (2025-03-01)

### Bug fixes

- Improve typing ([`b479203`](https://github.com/chemelli74/aiocomelit/commit/b4792033b170a071a8b588a1293bc0d649387a5c))


## v0.11.0 (2025-02-18)

### Features

- Add vedo connection via bridge ([`9a72c2a`](https://github.com/chemelli74/aiocomelit/commit/9a72c2a933176dc7f2b883dee829f73425734319))


### Build system

- Update ruff rules ([`47d591f`](https://github.com/chemelli74/aiocomelit/commit/47d591fb02cd9e2458e195a3b1057bc9ee4c726a))


### Documentation

- Add library_test info ([`eb22380`](https://github.com/chemelli74/aiocomelit/commit/eb223805a28356c74a2245b174983a96dee710f2))


### Testing

- Use boolean argument ([`528dc4b`](https://github.com/chemelli74/aiocomelit/commit/528dc4be85d20281c48aea1e896b4c9f10facd70))
- Fix library_test ([`e9574fe`](https://github.com/chemelli74/aiocomelit/commit/e9574fe00e552502211522ee4812d2f99c70bc86))


## v0.10.1 (2024-12-29)

### Bug fixes

- Logging level ([`e15b2d4`](https://github.com/chemelli74/aiocomelit/commit/e15b2d4550c08e2f0e752acc451077b8db99716c))


### Unknown

### Testing

- Cleanup .coveragerc (again) ([`15328cd`](https://github.com/chemelli74/aiocomelit/commit/15328cdc4913912a59345bca59576def0f4bab22))


## v0.10.0 (2024-11-01)

### Build system

- Revert to standard semantic release ([`7c41119`](https://github.com/chemelli74/aiocomelit/commit/7c411191f6675e4a8467dccb2963f76ef010fbe9))
- Migrate-config ([`5486ffa`](https://github.com/chemelli74/aiocomelit/commit/5486ffa15817c6fb57cec5df8cc52fb812b2ea23))
- Add commitlint to pre-commit ([`26d0c17`](https://github.com/chemelli74/aiocomelit/commit/26d0c17759835ed69cf9c8cec1447f134c966264))


### Testing

- Cleanup .coveragerc ([`3bc5782`](https://github.com/chemelli74/aiocomelit/commit/3bc578221e8b5e5354f7ab66025a37ca19aa636a))


### Bug fixes

- Fix license classifier ([`fdfbec9`](https://github.com/chemelli74/aiocomelit/commit/fdfbec9f2ca1feea4c4eb2ec8752eebf0e3ea53e))


### Features

- Drop python 3.11 support ([`72c1ecf`](https://github.com/chemelli74/aiocomelit/commit/72c1ecf81a23b38c35b89b4a1484cf33371de848))


## v0.9.1 (2024-06-30)

### Bug fixes

- Fix licensing classifier ([`3000743`](https://github.com/chemelli74/aiocomelit/commit/3000743b3779be01ffa121cff043900338a07468))


### Build system

- Minor updates ([`1e8316d`](https://github.com/chemelli74/aiocomelit/commit/1e8316da680062cc23d0dbf82d855af675b5923a))
- Use ruff instead of isort, black, flake8, bandit and some pre-… ([`8bcf252`](https://github.com/chemelli74/aiocomelit/commit/8bcf25250632e8bfd755460d3840bf731b52774e))


## v0.9.0 (2024-02-23)

### Features

- Add humidity management ([`1f7b9a9`](https://github.com/chemelli74/aiocomelit/commit/1f7b9a9e6b0c333bc7311c1e2a8fd40288e28394))


### Build system

- Revert config change for actions/checkout@v4 ([`0235b7c`](https://github.com/chemelli74/aiocomelit/commit/0235b7c935abf32c2dacc7b2265054a5b65d126d))


## v0.8.3 (2024-02-05)

### Bug fixes

- Queue clima calls ([`90ea471`](https://github.com/chemelli74/aiocomelit/commit/90ea4712beab163ea28de018524972761b176be7))


## v0.8.2 (2024-01-25)

### Bug fixes

- Move math to library ([`91a1a29`](https://github.com/chemelli74/aiocomelit/commit/91a1a2926eb245323617f3b72c1cd1b1adc44b5d))


## v0.8.1 (2024-01-25)

### Bug fixes

- Move set_clima_status to the correct api ([`28848c8`](https://github.com/chemelli74/aiocomelit/commit/28848c8944c9031ba84afc83b5510415be8f33ec))


## v0.8.0 (2024-01-25)

### Features

- Clima set status ([`58e1691`](https://github.com/chemelli74/aiocomelit/commit/58e1691929e25dad26d267c91ff80e8655f10f39))


### Refactoring

- Library_test.py params via json config file ([`0f46014`](https://github.com/chemelli74/aiocomelit/commit/0f4601449609e9e4b606008c433e40ad81f8b5b1))


## v0.7.5 (2024-01-25)

### Bug fixes

- Improve vedo config retrieval ([`3cf6a49`](https://github.com/chemelli74/aiocomelit/commit/3cf6a499714c42173c8c985043eb7a68731dd9d9))


## v0.7.4 (2024-01-22)

### Bug fixes

- Check session active on logout and close ([`0bda7c9`](https://github.com/chemelli74/aiocomelit/commit/0bda7c9980794f5cc77add854f9a1cf50d517b21))


### Build system

- Use fork to force python 3.11 ([`7c4540a`](https://github.com/chemelli74/aiocomelit/commit/7c4540a99484a6f2a237aff1904b9639cba642ed))
- Update semantic-release to 8.x ([`cdb720f`](https://github.com/chemelli74/aiocomelit/commit/cdb720ff504603b00afe4fca435e6b3ffc8437d9))
- Switch ci to python 3.11 ([`b5ac23e`](https://github.com/chemelli74/aiocomelit/commit/b5ac23ec862f01f29643c00175878d78b793e99d))


## v0.7.3 (2024-01-10)

### Bug fixes

- Not logged in edge cases ([`4363dbb`](https://github.com/chemelli74/aiocomelit/commit/4363dbb54d90f5a4fc77a2be17f0df8ef121a09a))


## v0.7.2 (2024-01-10)

### Bug fixes

- Handle notlogged sporadic status ([`92e5663`](https://github.com/chemelli74/aiocomelit/commit/92e56636d15f95fbbb26011331d53a31938c003d))


## v0.7.1 (2024-01-10)

### Bug fixes

- Improve cookies handling ([`fdf3bb5`](https://github.com/chemelli74/aiocomelit/commit/fdf3bb52173e6a9888d23b877c925c285676c3bb))


## v0.7.0 (2023-12-16)

### Features

- Make login a shared method ([`4862904`](https://github.com/chemelli74/aiocomelit/commit/4862904880eb6d73677f90e7f9a9e74e65d73368))


## v0.6.2 (2023-11-28)

### Bug fixes

- Close session only if available ([`2acca97`](https://github.com/chemelli74/aiocomelit/commit/2acca97ee3d92ae8bba9c6481ad4461398ccfd21))


## v0.6.1 (2023-11-28)

### Bug fixes

- Recreate closed aiohttp session ([`98dc8bc`](https://github.com/chemelli74/aiocomelit/commit/98dc8bc3d0bda3c95e4ea2476b32f52e94528473))


## v0.6.0 (2023-11-16)

### Features

- More alarm data and code cleanup ([`abddf2a`](https://github.com/chemelli74/aiocomelit/commit/abddf2a3e0ddef609c6461b59d5ee6a49a6d7ecd))


## v0.5.2 (2023-11-13)

### Bug fixes

- Disk i/o pint should run in executor ([`ad95ade`](https://github.com/chemelli74/aiocomelit/commit/ad95ade1aa6ad94f2433a1c80f828792ce0f6689))


## v0.5.1 (2023-11-13)

### Bug fixes

- Timestamp strftime for windows ([`1afe620`](https://github.com/chemelli74/aiocomelit/commit/1afe6208e3f0acfd370a8f38c52ae48da5064226))


## v0.5.0 (2023-11-10)

### Features

- Improve performances ([`e4f65cb`](https://github.com/chemelli74/aiocomelit/commit/e4f65cba64e570b0e17e4907f7b7c955c4b0195d))


## v0.4.0 (2023-11-09)

### Features

- Add more logging ([`70347fe`](https://github.com/chemelli74/aiocomelit/commit/70347fe92c3f315a4935aad71c8111891ac7b80a))


## v0.3.2 (2023-11-09)

### Bug fixes

- Alarm management ([`64da301`](https://github.com/chemelli74/aiocomelit/commit/64da301ffade967b99f9e8ad750a0363bc23d0a8))


## v0.3.1 (2023-11-05)

### Bug fixes

- Updated headers for new fw versions ([`1dd99c4`](https://github.com/chemelli74/aiocomelit/commit/1dd99c441f91bf28c83a0fa39ac5f46c38d915ae))


## v0.3.0 (2023-10-17)

### Features

- Alarm vedo full support ([`61b6ac2`](https://github.com/chemelli74/aiocomelit/commit/61b6ac2ab38a1ff79a40b7214c2425fd14577380))


## v0.2.0 (2023-10-07)

### Features

- Add http port parametrization ([`49540a2`](https://github.com/chemelli74/aiocomelit/commit/49540a298e10b502f159c638918d610a26194348))


## v0.1.2 (2023-10-07)

### Bug fixes

- Variable in _login() ([`9820838`](https://github.com/chemelli74/aiocomelit/commit/9820838d95cd925c803150f0b3559058a6b8e08c))


## v0.1.1 (2023-10-07)

### Bug fixes

- Logout() ([`5595e39`](https://github.com/chemelli74/aiocomelit/commit/5595e3996fc9fbca4a15c3ed5e92293d6604c3a1))


## v0.1.0 (2023-10-06)

### Features

- Add irrigation and scenario devices ([`fd8c461`](https://github.com/chemelli74/aiocomelit/commit/fd8c46159af2c381bbe96c9c4a498b2d911cc31c))


### Unknown

## v0.0.9 (2023-09-25)

### Bug fixes

- Improve login with pin ([`87951b7`](https://github.com/chemelli74/aiocomelit/commit/87951b73447e866a92ca2cf4cbc94dcc2126bfb6))


## v0.0.8 (2023-09-22)

### Bug fixes

- Logging level ([`8464f94`](https://github.com/chemelli74/aiocomelit/commit/8464f94bd347a75b672c3abf30540b1bea291610))


## v0.0.7 (2023-09-22)

### Bug fixes

- Login (and code optimization) ([`cd16d40`](https://github.com/chemelli74/aiocomelit/commit/cd16d40848285cd24faa8f7ed81d872b338d3848))


### Build system

- Prepare changes for pre-commit autoupdate ([`36f2708`](https://github.com/chemelli74/aiocomelit/commit/36f270816981458ec8f85ca17fd66f1f175acf39))
- Fix poetry lock hook ([`572723c`](https://github.com/chemelli74/aiocomelit/commit/572723cba4f832911837910fc07bd493a4fcabe9))
- Pre-commit autoupdate, labels permissions ([`7bc48d9`](https://github.com/chemelli74/aiocomelit/commit/7bc48d9ca9525f8fb012731a96b1f72b0812a44c))


## v0.0.6 (2023-09-05)

### Bug fixes

- Labels ([`e903a8c`](https://github.com/chemelli74/aiocomelit/commit/e903a8c5782995bc2f5b187778d48c002236b4a9))


## v0.0.5 (2023-07-19)

### Unknown

### Bug fixes

- Commlint ([`1b1e836`](https://github.com/chemelli74/aiocomelit/commit/1b1e836b9b6f6f21999e2499af1d15c995e4cd7d))
