<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="docs/public/logo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/public/logo.svg">
  <img src="docs/public/logo.svg" alt="MORTIF, the Z-order curve written in fifteen brush strokes" width="320">
</picture>

#### *Morton Z-order codes in pure Fortran*

### **MORT**on **I**ndexer (Z-order) **F**ortran environment

> Four `elemental` procedures in one module: `morton2D` and `morton3D` interleave the bits of two or three 32-bit
> indexes into one 64-bit Morton code, `demorton2D` and `demorton3D` take it apart again, on scalars and arrays alike.

[![Version](https://img.shields.io/github/v/release/szaghi/MORTIF?label=version)](https://github.com/szaghi/MORTIF/releases)
[![CI](https://github.com/szaghi/MORTIF/actions/workflows/ci.yml/badge.svg)](https://github.com/szaghi/MORTIF/actions/workflows/ci.yml)
[![Fortran](https://img.shields.io/badge/Fortran-modern-734f96?logo=fortran&logoColor=white)](https://fortran-lang.org/)
[![License: GPL v3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE.gpl3.md)
[![License: BSD-2](https://img.shields.io/badge/license-BSD--2--Clause-blue)](LICENSE.bsd-2.md)
[![License: BSD-3](https://img.shields.io/badge/license-BSD--3--Clause-blue)](LICENSE.bsd-3.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE.mit.md)

<div>
<table>
<tr>
<td><b>🔢 2-D codes</b><br><sub><code>morton2D</code> interleaves the bits of two 32-bit indexes into one 64-bit code, <code>i</code> on the even bits and <code>j</code> on the odd ones; <code>demorton2D</code> is its exact inverse. <a href="https://szaghi.github.io/MORTIF/guide/api-reference#morton2d">morton2D</a></sub></td>
<td><b>📐 3-D codes</b><br><sub><code>morton3D</code> and <code>demorton3D</code> do the same for three indexes, <code>i</code>, <code>j</code> and <code>k</code> on every third bit; the 64-bit code holds up to 21 significant bits per index. <a href="https://szaghi.github.io/MORTIF/guide/api-reference#morton3d">morton3D</a></sub></td>
</tr>
<tr>
<td><b>⚡ Elemental</b><br><sub>All four procedures are <code>elemental</code>: one call encodes an array of points or decodes an array of codes, with no loop of yours. <a href="https://szaghi.github.io/MORTIF/guide/usage#elemental-use-on-arrays">Arrays</a></sub></td>
<td><b>📏 The bits you need</b><br><sub>The optional <code>b</code> restricts the encoding to 2, 4, 8, 16 or 32 significant bits per index. No range check, no allocation, no system call. <a href="https://szaghi.github.io/MORTIF/guide/usage#optional-b-parameter">Significant bits</a></sub></td>
</tr>
<tr>
<td><b>🧩 One module, one dependency</b><br><sub>The library is the module <code>mortif</code>, in one file, <code>src/lib/mortif.f90</code>; its only dependency is PENF, for the integer kinds. <a href="https://szaghi.github.io/MORTIF/guide/api-reference">API reference</a></sub></td>
<td><b>📦 FoBiS, fpm or one line</b><br><sub>Build it with FoBiS or fpm, use it as a dependency of either, or install the latest release into <code>~/.local</code> with one line, with a pkg-config file. <a href="https://szaghi.github.io/MORTIF/guide/installation">Installation</a></sub></td>
</tr>
</table>
</div>

<table>
<tr>
<td width="33%"><a href="https://szaghi.github.io/MORTIF/guide/usage"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/zorder-2d-dark.svg"><img src="docs/public/gallery/zorder-2d.svg" alt="An 8 by 8 grid: each cell holds its morton2D code, the curve joins the cells demorton2D decodes from the codes 0 to 63"></picture></a><br><sub><b>2-D Z-order</b>: the codes of an 8 × 8 grid and the curve they trace</sub></td>
<td width="33%"><a href="https://szaghi.github.io/MORTIF/guide/usage"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/zorder-3d-dark.svg"><img src="docs/public/gallery/zorder-3d.svg" alt="A 4 by 4 by 4 grid: the points demorton3D decodes from the codes 0 to 63, eight blocks of eight in Z-order"></picture></a><br><sub><b>3-D Z-order</b>: the codes 0 to 63 decoded on a 4 × 4 × 4 grid</sub></td>
<td width="33%"><a href="https://szaghi.github.io/MORTIF/guide/api-reference#morton3d"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/interleave-dark.svg"><img src="docs/public/gallery/interleave.svg" alt="morton3D of i = 5, j = 3, k = 6: the bits of the three indexes spread over the nine bits of the code 371"></picture></a><br><sub><b>Bit interleaving</b>: <code>morton3D(5, 3, 6)</code> is 371, bit by bit</sub></td>
</tr>
</table>

**[Full documentation](https://szaghi.github.io/MORTIF/)**: [guide](https://szaghi.github.io/MORTIF/guide/) · [installation](https://szaghi.github.io/MORTIF/guide/installation) · [usage](https://szaghi.github.io/MORTIF/guide/usage) · [API reference](https://szaghi.github.io/MORTIF/guide/api-reference) · [API](https://szaghi.github.io/MORTIF/api/)

</div>

---

## Quick start

```bash
git clone https://github.com/szaghi/MORTIF && cd MORTIF
fobis fetch                                                   # PENF
fobis build --mode static-gnu                                 # static/libmortif.a, modules in static/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh     # the correctness test
```

or install the latest release into `~/.local` in one line (the
[installation page](https://szaghi.github.io/MORTIF/guide/installation) has its options):

```bash
curl -fsSL https://github.com/szaghi/MORTIF/releases/latest/download/install.sh | bash
```

as a FoBiS dependency, in the `fobos` of your project (then `fobis fetch && fobis build`):

```ini
[dependencies]
deps_dir = src/third_party
PENF     = https://github.com/szaghi/PENF :: branch=master     # MORTIF's own dependency: fobis fetch is not transitive
MORTIF   = https://github.com/szaghi/MORTIF :: branch=master
```

or as an fpm dependency, in your `fpm.toml`:

```toml
[dependencies]
MORTIF = { git = "https://github.com/szaghi/MORTIF", branch = "master" }
```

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

The [guide](https://szaghi.github.io/MORTIF/guide/) explains the Z-order and every procedure with examples
([usage](https://szaghi.github.io/MORTIF/guide/usage)); the [API](https://szaghi.github.io/MORTIF/api/) is generated
from the sources.

## Authors

**[Stefano Zaghi](https://github.com/szaghi)**
> *Chief Yak Shaver & Serial Library Resurrector* — spends a whole module shuffling bits so that neighbours in space stay neighbours in memory

## License

MORTIF is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
