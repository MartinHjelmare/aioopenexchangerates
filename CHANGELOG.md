# CHANGELOG

<!-- version list -->

## v0.9.0 (2026-12-26)

### Bug Fixes

- Do not close a session that the caller owns
  ([#237](https://github.com/MartinHjelmare/aioopenexchangerates/pull/237),
  [`a048ff4`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/a048ff40b94b81e7dc18bd72c99d8d2c20c61a32))

### Features

- Add API error details to errors
  ([#236](https://github.com/MartinHjelmare/aioopenexchangerates/pull/236),
  [`65d3b2d`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/65d3b2d6e1c0f3f626662f6a616be7872a8f52dd))

### Breaking Changes

- The public attribute `Client.session` is removed. Give the session to `Client` when you make the
  client.


## v0.8.0 (2026-12-26)

### Bug Fixes

- Convert response read and parse errors to library errors
  ([#233](https://github.com/MartinHjelmare/aioopenexchangerates/pull/233),
  [`a97432a`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/a97432a0dfed40d71e61089c882e2d75a696f171))

- Send the API key in the Authorization header
  ([#234](https://github.com/MartinHjelmare/aioopenexchangerates/pull/234),
  [`d2263d9`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/d2263d9916b2b53f0eded1a7a21f29ab6a8822ea))

### Breaking Changes

- The public method Client.request is removed. Use get_latest and get_currencies.


## v0.7.0 (2026-03-06)

### Build System

- Run copier update ([#129](https://github.com/MartinHjelmare/aioopenexchangerates/pull/129),
  [`e698bcf`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/e698bcfc36ad90487ca94341e77db5999215b4ab))

### Chores

- Require Python 3.13 ([#170](https://github.com/MartinHjelmare/aioopenexchangerates/pull/170),
  [`98eb67f`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/98eb67fd702e9fc8047ecd3a91cd6901b86ba62f))

### Breaking Changes

- Drop support for Python 3.11 and 3.12


## v0.6.21 (2025-02-24)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.13
  ([`736e7d6`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/736e7d6e4d62ff2611225ac56186a6d673710116))


## v0.6.20 (2025-02-06)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.12
  ([`f55e9e0`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/f55e9e0d706706449b5afdfa3efefb37973c27be))


## v0.6.19 (2024-12-19)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.11
  ([`010dd9b`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/010dd9b8c34d28eaf76e37e6a2e68f1a2b086d85))


## v0.6.18 (2024-12-06)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.10
  ([`62bcd1a`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/62bcd1a1634932a4d85b8dacceb6edcc820c8af4))


## v0.6.17 (2024-12-02)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.9
  ([`01745be`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/01745be8852451b17e771007db2ffef309e3dd79))


## v0.6.16 (2024-11-27)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.8
  ([`d6aba83`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/d6aba83f5c29c776adbb3dbd99c3c4e24bff18bf))


## v0.6.15 (2024-11-23)

### Bug Fixes

- **deps**: Update dependency mashumaro to v3.15
  ([`91394b7`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/91394b7423728a261509dd060b5303ab45c0e599))


## v0.6.14 (2024-11-21)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.7
  ([`6a8a450`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/6a8a45053c45fdf672204d8a2a07606d4f51c8c5))


## v0.6.13 (2024-11-19)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.6
  ([`7117e18`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/7117e1815ab4ff34821e2c0d29e890b288d71a97))


## v0.6.12 (2024-11-19)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.4
  ([`dc69a18`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/dc69a18dd69fdeac1d2dd0f4468a5d1f58b4f481))


## v0.6.11 (2024-11-19)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.3
  ([`ceca9fe`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/ceca9fee1c3aba26440ff753bdc9f7619998aacb))


## v0.6.10 (2024-11-15)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.2
  ([`ad384b1`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/ad384b104eba425d79594986f33a6c433cba4401))


## v0.6.9 (2024-11-14)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.11.1
  ([#114](https://github.com/MartinHjelmare/aioopenexchangerates/pull/114),
  [`2d7cb2d`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/2d7cb2d954320f56bdbc57f6215673ae5cb9c6a1))


## v0.6.8 (2024-10-24)

### Bug Fixes

- **deps**: Update dependency mashumaro to v3.14
  ([`ad4ba39`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/ad4ba3924158f28081969edb116ede0e6a1d3f41))


## v0.6.7 (2024-10-11)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.10
  ([`1024dcd`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/1024dcdbaa03dd0cac877c09e3f5695365b39004))


## v0.6.6 (2024-10-04)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.9
  ([`f5f0808`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/f5f0808d0f106a08607f7a8af380ede6dea88979))


## v0.6.5 (2024-09-29)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.8
  ([`c9c3d18`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/c9c3d187cab9498d4c6502a6ce0443da5062f2ae))


## v0.6.4 (2024-09-28)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.7
  ([`4941251`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/49412519871d74c55326294f5cddd8bb04578af9))


## v0.6.3 (2024-09-25)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.6
  ([`66dadf3`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/66dadf30d65b01c6324b11f8705233e93df11777))


## v0.6.2 (2024-08-20)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.5
  ([`90c0c65`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/90c0c6553887ac90f539b815471361e4b69515f1))


## v0.6.1 (2024-08-18)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.4
  ([`4fc0e2b`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/4fc0e2b9e9b7b4d15444b3503f0e0f7b9225d618))


## v0.6.0 (2024-08-10)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.3
  ([`7833936`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/78339361bf152b031df58b59757acd0006e9c615))

### Chores

- Require python 3.11 ([#100](https://github.com/MartinHjelmare/aioopenexchangerates/pull/100),
  [`1bfbae5`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/1bfbae53cbd312b5c4e4a96f562208d3a3c98d9b))

### Breaking Changes

- Drop support for python 3.9 and 3.10


## v0.5.0 (2024-08-10)

### Features

- Use mashumaro instead of pydantic
  ([#98](https://github.com/MartinHjelmare/aioopenexchangerates/pull/98),
  [`d03c617`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/d03c6171f73a04581cf222baa0ba9b6200b30864))


## v0.4.16 (2024-08-08)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.2
  ([`44837cb`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/44837cb2537940c0edfb4f2a7de87f627e854b54))


## v0.4.15 (2024-08-05)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.1
  ([`0771f50`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/0771f5076e254309af8dbd3d85a6bc4d9f5e3e2a))


## v0.4.14 (2024-07-31)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.10.0
  ([`ee1be20`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/ee1be20950c9a717a8df1f9110f36dce5559fdb3))


## v0.4.13 (2024-06-20)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.17
  ([`efec0e3`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/efec0e39a10285005073c9a103e31b502cbf99b5))


## v0.4.12 (2024-06-12)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.16
  ([`e0570ef`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/e0570ef72592c655a7dc2c224b1049afba72770f))


## v0.4.11 (2024-04-16)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.5
  ([`98847da`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/98847da59a4342541893d6f760723e8881b12fc5))


## v0.4.10 (2024-04-12)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.4
  ([`1f8da42`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/1f8da4282e75da83aeca6a2f6486a63f008ffb54))


## v0.4.9 (2024-04-03)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.15
  ([`0b713af`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/0b713af86134197b761ac7065419ba086e3cc01e))


## v0.4.8 (2024-01-30)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.3
  ([`1bb22bb`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/1bb22bb49f74466b5419222858fb53be87d28d65))


## v0.4.7 (2024-01-29)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.2
  ([`0c07e85`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/0c07e85f6a0171a46ea673b05c80396766c2712c))


## v0.4.6 (2024-01-19)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.14
  ([`96f05ce`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/96f05ce27b2a4148b281df64a99bc3f7e64432b7))


## v0.4.5 (2023-11-26)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.1
  ([`4d30d83`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/4d30d83cb613d06e1f5ce9c9a7f91f7a34632254))


## v0.4.4 (2023-11-21)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.9.0
  ([#79](https://github.com/MartinHjelmare/aioopenexchangerates/pull/79),
  [`f9c8fd4`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/f9c8fd431d8a9309d420a23eba0f5d6297888021))


## v0.4.3 (2023-10-18)

### Bug Fixes

- **deps**: Update dependency aiohttp to v3.8.6
  ([`ab3755f`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/ab3755f65b61babd42dbf3c4246c00336fe4e862))

- **deps**: Update dependency pydantic to v1.10.13
  ([`f817596`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/f8175963dc31d6330d1736e5eb19c8679b015086))


## v0.4.2 (2023-03-23)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.7
  ([`b5990ed`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/b5990ed556057d3012b8cec3c53dabdc3aebdc8d))

### Documentation

- Try to fix build attempt 1 ([#58](https://github.com/MartinHjelmare/aioopenexchangerates/pull/58),
  [`f364917`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/f364917d01ff5a717fb44c7f2d44370e5ed5940d))


## v0.4.1 (2023-03-16)

### Bug Fixes

- **deps**: Update dependency pydantic to v1.10.6
  ([`c892ed2`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/c892ed29cad2ec96ed99e79ea60d58f7435bda2e))


## v0.4.0 (2022-08-05)

### Features

- Support currencies endpoint
  ([#25](https://github.com/MartinHjelmare/aioopenexchangerates/pull/25),
  [`223af5c`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/223af5c7f32aa9426b726d2c75570b86af462dad))


## v0.3.0 (2022-07-31)

### Documentation

- Add usage docs ([#20](https://github.com/MartinHjelmare/aioopenexchangerates/pull/20),
  [`d7b5272`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/d7b5272f490800e27a18b4648a5a13ce6a539d1b))

### Features

- Improve error handling ([#23](https://github.com/MartinHjelmare/aioopenexchangerates/pull/23),
  [`b03716c`](https://github.com/MartinHjelmare/aioopenexchangerates/commit/b03716cea3494071f387f83ca1c825b1b585906e))


## v0.2.0 (2022-07-29)

- Initial Release
