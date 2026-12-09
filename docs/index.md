---
layout: home

hero:
  name: MORTIF
  text: Morton Z-order codes in pure Fortran
  tagline: "MORTon Indexer (Z-order) Fortran environment: Four elemental procedures in one module: morton2D and morton3D interleave the bits of two or three 32-bit indexes into one 64-bit Morton code, demorton2D and demorton3D take it apart again, on scalars and arrays alike."
  image:
    light: /logo.svg
    dark: /logo-dark.svg
    alt: MORTIF (MORTon Indexer (Z-order) Fortran environment), the Z-order curve written in fifteen brush strokes
  actions:
    - theme: brand
      text: Quick start
      link: /guide/installation
    - theme: alt
      text: Reference
      link: /guide/api-reference
    - theme: alt
      text: API
      link: /api/
    - theme: alt
      text: Usage
      link: /guide/usage
    - theme: alt
      text: View on GitHub
      link: https://github.com/szaghi/MORTIF

features:
  - icon:
      light: /icons/encode-2d.svg
      dark: /icons/encode-2d-dark.svg
      width: 44
      height: 44
    title: 2-D codes
    details: morton2D interleaves the bits of two 32-bit indexes into one 64-bit code, i on the even bits and j on the odd ones; demorton2D is its exact inverse.
    link: /guide/api-reference#morton2d
    linkText: morton2D
  - icon:
      light: /icons/encode-3d.svg
      dark: /icons/encode-3d-dark.svg
      width: 44
      height: 44
    title: 3-D codes
    details: morton3D and demorton3D do the same for three indexes, i, j and k on every third bit; the 64-bit code holds up to 21 significant bits per index.
    link: /guide/api-reference#morton3d
    linkText: morton3D
  - icon:
      light: /icons/elemental.svg
      dark: /icons/elemental-dark.svg
      width: 44
      height: 44
    title: Elemental
    details: All four procedures are elemental — one call encodes an array of points or decodes an array of codes, with no loop of yours.
    link: /guide/usage#elemental-use-on-arrays
    linkText: Arrays
  - icon:
      light: /icons/interleave.svg
      dark: /icons/interleave-dark.svg
      width: 44
      height: 44
    title: The bits you need
    details: The optional b restricts the encoding to 2, 4, 8, 16 or 32 significant bits per index. No range check, no allocation, no system call.
    link: /guide/usage#optional-b-parameter
    linkText: Significant bits
  - icon:
      light: /icons/test-first.svg
      dark: /icons/test-first-dark.svg
      width: 44
      height: 44
    title: One module, one dependency
    details: The library is the module mortif, in one file, src/lib/mortif.f90; its only dependency is PENF, for the integer kinds.
    link: /guide/api-reference
    linkText: API reference
  - icon:
      light: /icons/build-systems.svg
      dark: /icons/build-systems-dark.svg
      width: 44
      height: 44
    title: FoBiS, fpm or one line
    details: Build it with FoBiS or fpm, use it as a dependency of either, or install the latest release into ~/.local with one line, with a pkg-config file.
    link: /guide/installation
    linkText: Installation
---

<script setup>
import { VPTeamMembers } from 'vitepress/theme-without-fonts'

const authors = [
  {
    avatar: 'https://github.com/szaghi.png',
    name: 'Stefano Zaghi',
    title: 'Chief Yak Shaver & Serial Library Resurrector',
    desc: 'Spends a whole module shuffling bits so that neighbours in space stay neighbours in memory.',
    links: [{ icon: 'github', link: 'https://github.com/szaghi' }],
  },
]
</script>

## Quick start

::: code-group

```bash [FoBiS]
git clone https://github.com/szaghi/MORTIF && cd MORTIF
fobis fetch                                                   # PENF
fobis build --mode static-gnu                                 # static/libmortif.a, modules in static/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh     # the correctness test
```

```bash [installer]
# the latest release, into ~/.local
curl -fsSL https://github.com/szaghi/MORTIF/releases/latest/download/install.sh | bash
```

```ini [fobos]
[dependencies]
deps_dir = src/third_party
PENF     = https://github.com/szaghi/PENF :: branch=master     # MORTIF's own dependency: fobis fetch is not transitive
MORTIF   = https://github.com/szaghi/MORTIF :: branch=master
```

```toml [fpm.toml]
[dependencies]
MORTIF = { git = "https://github.com/szaghi/MORTIF", branch = "master" }
```

:::

Encode a point, decode its code, encode four points in one call:

```fortran
use, intrinsic :: iso_fortran_env, only : int32, int64
use mortif
integer(int32) :: i, j, k
integer(int64) :: code, codes(4)

code = morton3D(i=5_int32, j=3_int32, k=6_int32)   ! 371: the bits of i, j and k interleaved
call demorton3D(code=code, i=i, j=j, k=k)          ! i=5, j=3, k=6: the exact inverse
codes = morton2D(i=[0_int32, 1_int32, 2_int32, 3_int32], &
                 j=[0_int32, 0_int32, 1_int32, 1_int32])   ! elemental: 0 1 6 7
```

The [guide](/guide/) explains the Z-order and every procedure with examples ([usage](/guide/usage)); the
[installation page](/guide/installation) has the installer's options; the [API](/api/) is generated from the sources.

## Gallery

The codes MORTIF computes, drawn: `scripts/gallery.sh` builds the library, runs `scripts/gallery_zorder.f90` and
draws its output with `scripts/zorder_svg.py`.

<div class="mortif-gallery">

<figure>

[![An 8 by 8 grid: each cell holds its morton2D code, the curve joins the cells demorton2D decodes from the codes 0 to 63](/gallery/zorder-2d.svg){.light-only}![An 8 by 8 grid: each cell holds its morton2D code, the curve joins the cells demorton2D decodes from the codes 0 to 63](/gallery/zorder-2d-dark.svg){.dark-only}](/guide/usage)

<figcaption>

**[2-D Z-order](/guide/usage)**: the `morton2D` codes of an 8 × 8 grid, and the curve through the cells
`demorton2D` decodes from 0 to 63.

</figcaption>
</figure>

<figure>

[![A 4 by 4 by 4 grid: the points demorton3D decodes from the codes 0 to 63, eight blocks of eight in Z-order](/gallery/zorder-3d.svg){.light-only}![A 4 by 4 by 4 grid: the points demorton3D decodes from the codes 0 to 63, eight blocks of eight in Z-order](/gallery/zorder-3d-dark.svg){.dark-only}](/guide/usage)

<figcaption>

**[3-D Z-order](/guide/usage)**: the codes 0 to 63 decoded on a 4 × 4 × 4 grid, eight blocks of eight, each a
2 × 2 × 2 cube in Z-order.

</figcaption>
</figure>

<figure>

[![morton3D of i = 5, j = 3, k = 6: the bits of the three indexes spread over the nine bits of the code 371](/gallery/interleave.svg){.light-only}![morton3D of i = 5, j = 3, k = 6: the bits of the three indexes spread over the nine bits of the code 371](/gallery/interleave-dark.svg){.dark-only}](/guide/api-reference#morton3d)

<figcaption>

**[Bit interleaving](/guide/api-reference#morton3d)**: `morton3D(5, 3, 6)` is 371, bit by bit; `demorton3D` gives
the three indexes back.

</figcaption>
</figure>

</div>

## Authors

<VPTeamMembers size="medium" :members="authors" />

Issues and pull requests are welcome: see [Contributing](/guide/contributing).

## License

MORTIF is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](https://github.com/szaghi/MORTIF/blob/master/LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](https://github.com/szaghi/MORTIF/blob/master/LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](https://github.com/szaghi/MORTIF/blob/master/LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](https://github.com/szaghi/MORTIF/blob/master/LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
