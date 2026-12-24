# Third-party build and runtime scope

## Distributed work

The project contains original MIT-licensed code and uses the Python standard library. The independently inspected wheel at the audited revision contained exactly nine expected entries, the project's MIT license, no third-party code, and no `Requires-Dist` entries. Python itself is a separately installed prerequisite. The project does not distribute Python, the CI runner, build-tool wheels, GitHub Actions code, or vendored dependency sources. This notice is a bounded source/wheel review, not a certification or legal opinion.

## Build-only tools and exact observed license review

- [setuptools 84.2.1](https://pypi.org/project/setuptools/84.2.1/) — [MIT](https://github.com/pypa/setuptools/blob/v84.2.1/LICENSE).
- [pip 26.3.1](https://pypi.org/project/pip/26.3.1/) — [MIT](https://github.com/pypa/pip/blob/26.3.1/LICENSE.txt).
- Earlier local replay used pip 26.3 and wheel 0.48.0, not the exact hosted build. Wheel's separate [upstream MIT notice](https://github.com/pypa/wheel/blob/0.48.0/LICENSE.txt) is linked for that local tool.

The [hosted source qualification](../docs/LOCAL-VALIDATION.md) includes the observed vendored metadata and notice-file hashes. Independent review checked 34 distinct vendored notice files from the exact official pip and setuptools source versions, plus the two build tools' primary notices, byte-for-byte by SHA-256 against the hosted job records. In addition, the four observed job inventories were identical and 20 duplicated pip dist-info notice file entries matched their corresponding vendor copies. The observed tool inventories identify 30 vendored component records; license terms are attached to those separately distributed tools, not incorporated into this repository or its product wheel. Notably, setuptools's autocommand notice is LGPLv3, and the certifi CA bundle notice included in pip is MPL-2.0; these are build-tool transitive components, not product dependencies.

| Observed parent | Vendored component names/versions (build only) |
| --- | --- |
| setuptools | autocommand 2.2.2; backports.tarfile 1.2.0; importlib_metadata 8.7.1; jaraco.context 6.1.0; jaraco.functools 4.4.0; jaraco.text 4.0.0; more-itertools 10.8.0; packaging 26.3; platformdirs 4.4.0; tomli 2.4.0; wheel 0.46.3; zipp 3.23.0 |
| pip | CacheControl 0.14.4; certifi 2026.10.23; distlib 0.4.4; distro 1.9.0; idna 3.20; msgpack 1.2.4; packaging 26.3; platformdirs 4.12.4; pygments 2.21.0; pyproject-hooks 1.3.3; requests 2.34.2; resolvelib 1.2.1; rich 15.0.0; setuptools 70.3.0; tomli 2.3.2; tomli-w 1.2.0; truststore 0.10.5; urllib3 2.8.0 |

The following linked license/notice contents were independently matched to the hosted hash. These are references to authoritative upstream sources, not copied license bodies or bundled code.

| Build tool | Exact upstream notice | Matched SHA-256 |
| --- | --- | --- |
| setuptools | [autocommand-2.2.2.dist-info/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/autocommand-2.2.2.dist-info/LICENSE) | `ade78d04982d69972d444a8e14a94f87a2334dd3855cc80348ea8e240aa0df2d` |
| setuptools | [backports.tarfile-1.2.0.dist-info/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/backports.tarfile-1.2.0.dist-info/LICENSE) | `86da0f01aeae46348a3c3d465195dc1ceccde79f79e87769a64b8da04b2a4741` |
| setuptools | [importlib_metadata-8.7.1.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/importlib_metadata-8.7.1.dist-info/licenses/LICENSE) | `458502e12d97bbf64438606a20044aa85eb05fb0a8a807bb35dbec253fd1fc04` |
| setuptools | [jaraco.text-4.0.0.dist-info/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/jaraco.text-4.0.0.dist-info/LICENSE) | `86da0f01aeae46348a3c3d465195dc1ceccde79f79e87769a64b8da04b2a4741` |
| setuptools | [jaraco_context-6.1.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/jaraco_context-6.1.0.dist-info/licenses/LICENSE) | `9755a18519666e5f0f4cae3daad3d7012bcae48a600b31237d75e9fe134e6683` |
| setuptools | [jaraco_functools-4.4.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/jaraco_functools-4.4.0.dist-info/licenses/LICENSE) | `5a57cb4db85e2a2dd88c290628908add57e3451449e0a9a71fdfb38776fd759d` |
| setuptools | [more_itertools-10.8.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/more_itertools-10.8.0.dist-info/licenses/LICENSE) | `09f1c8c9e941af3e584d59641ea9b87d83c0cb0fd007eb5ef391a7e2643c1a46` |
| setuptools | [packaging-26.3.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/packaging-26.3.dist-info/licenses/LICENSE) | `cad1ef5bd340d73e074ba614d26f7deaca5c7940c3d8c34852e65c4909686c48` |
| setuptools | [packaging-26.3.dist-info/licenses/LICENSE.APACHE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/packaging-26.3.dist-info/licenses/LICENSE.APACHE) | `0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594` |
| setuptools | [packaging-26.3.dist-info/licenses/LICENSE.BSD](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/packaging-26.3.dist-info/licenses/LICENSE.BSD) | `b70e7e9b742f1cc6f948b34c16aa39ffece94196364bc88ff0d2180f0028fac5` |
| setuptools | [platformdirs-4.4.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/platformdirs-4.4.0.dist-info/licenses/LICENSE) | `29e0fd62e929850e86eb28c3fdccf0cefdf4fa94879011cffb3d0d4bed6d4db6` |
| setuptools | [tomli-2.4.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/tomli-2.4.0.dist-info/licenses/LICENSE) | `b80816b0d530b8accb4c2211783790984a6e3b61922c2b5ee92f3372ab2742fe` |
| setuptools | [wheel-0.46.3.dist-info/licenses/LICENSE.txt](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/wheel-0.46.3.dist-info/licenses/LICENSE.txt) | `30c23618679108f3e8ea1d2a658c7ca417bdfc891c98ef1a89fa4ff0c9828654` |
| setuptools | [zipp-3.23.0.dist-info/licenses/LICENSE](https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_vendor/zipp-3.23.0.dist-info/licenses/LICENSE) | `5a57cb4db85e2a2dd88c290628908add57e3451449e0a9a71fdfb38776fd759d` |
| pip | [cachecontrol/LICENSE.txt](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/cachecontrol/LICENSE.txt) | `86eeee87be2a43f3ff1f56496f451f69243926f025fedbb033666c304c4c161b` |
| pip | [certifi/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/certifi/LICENSE) | `e93716da6b9c0d5a4a1df60fe695b370f0695603d21f6f83f053e42cfc10caf7` |
| pip | [distlib/LICENSE.txt](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/distlib/LICENSE.txt) | `808e10c8a6ab8deb149ff9b3fb19f447a808094606d712a9ca57fead3552599d` |
| pip | [distro/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/distro/LICENSE) | `cb5e8e7e5f4a3988e1063c142c60dc2df75605f4c46515e776e3aca6df976e14` |
| pip | [idna/LICENSE.md](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/idna/LICENSE.md) | `1a9a4f0e3d479a27240ddd59a9137a66ab4a0f9dfdc8ca6188cc0bfd85187f04` |
| pip | [msgpack/COPYING](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/msgpack/COPYING) | `492dedba85da5872f78e6091bcd1fea474d660d35acb4dee964b8aab3f007427` |
| pip | [packaging/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/packaging/LICENSE) | `cad1ef5bd340d73e074ba614d26f7deaca5c7940c3d8c34852e65c4909686c48` |
| pip | [packaging/LICENSE.APACHE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/packaging/LICENSE.APACHE) | `0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594` |
| pip | [packaging/LICENSE.BSD](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/packaging/LICENSE.BSD) | `b70e7e9b742f1cc6f948b34c16aa39ffece94196364bc88ff0d2180f0028fac5` |
| pip | [pkg_resources/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/pkg_resources/LICENSE) | `86da0f01aeae46348a3c3d465195dc1ceccde79f79e87769a64b8da04b2a4741` |
| pip | [platformdirs/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/platformdirs/LICENSE) | `29e0fd62e929850e86eb28c3fdccf0cefdf4fa94879011cffb3d0d4bed6d4db6` |
| pip | [pygments/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/pygments/LICENSE) | `a9d66f1d526df02e29dce73436d34e56e8632f46c275bbdffc70569e882f9f17` |
| pip | [pyproject_hooks/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/pyproject_hooks/LICENSE) | `1b22b049b5267d6dfc23a67bf4a84d8ec04b9fdfb1a51d360e42b4342c8b4154` |
| pip | [requests/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/requests/LICENSE) | `09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b` |
| pip | [resolvelib/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/resolvelib/LICENSE) | `f388fd38cad13112c1dc0f669bbe80e7f84541edbafb72f3030d2ca7642c3c9d` |
| pip | [rich/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/rich/LICENSE) | `deed7c17a4318158190a3ea239cc879a5a50271cebb98ae7025f48fbe58dca15` |
| pip | [tomli/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/tomli/LICENSE) | `b80816b0d530b8accb4c2211783790984a6e3b61922c2b5ee92f3372ab2742fe` |
| pip | [tomli_w/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/tomli_w/LICENSE) | `b80816b0d530b8accb4c2211783790984a6e3b61922c2b5ee92f3372ab2742fe` |
| pip | [truststore/LICENSE](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/truststore/LICENSE) | `33be7b7e8fa4fd19b1760e1a8ed8a668bdab852c91b692dd41424bcb725a9fca` |
| pip | [urllib3/LICENSE.txt](https://github.com/pypa/pip/blob/26.3.1/src/pip/_vendor/urllib3/LICENSE.txt) | `130e3a64d5fdd5d096a752694634a7d9df284469de86e5732100268041e3d686` |

## CI action scope

Both pinned action versions' upstream source licenses and production package-lock declarations were inspected.

| Action & source license | Exact package lock | Production dependencies and declared license counts |
| --- | --- | --- |
| [actions/checkout v7.0.1 — MIT](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) | [pinned lockfile](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/package-lock.json) | 24 (21 MIT, 2 ISC, 1 Apache-2.0) |
| [actions/setup-python v7.1.0 — MIT](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/LICENSE) | [pinned lockfile](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/package-lock.json) | 46 (40 MIT, 2 ISC, 1 Apache-2.0 AND BSD-3-Clause, 1 Apache-2.0, 1 BlueOak-1.0.0, 1 0BSD) |

Counts describe production entries in the upstream lockfiles, excluding root and dev-only entries; no missing declared license was seen in those production entries. They do not establish complete analysis of bundled JavaScript or every recursive upstream source file. Actions execute on GitHub-hosted CI; this project does not distribute them.

## Limitations and future releases

No third-party work from the above tools was copied into our runtime or wheel. The all-environment legal review remains incomplete, including Python/OS, runner components, action bundle verification and other toolchain internals. CI therefore continues to report `complete_license_review: false` honestly. Reopen the review if runtime dependencies or distribution contents change. Source-only publication does not imply approval to publish to a package registry, repackage build tools, make trademark claims, or claim financial/compliance authority.
