#!/usr/bin/env bash
# Render the gallery of the landing pages: the Z-order curve drawn from the codes MORTIF computes, as SVG images.
#
#   docs/public/gallery/<name>.svg and <name>-dark.svg    generated here, never edited by hand
#
# MORTIF draws no figures: the gallery draws its codes. This script copies the library and the fobos into a temporary
# directory (the work tree stays clean), fetches PENF and builds the library there (fobis, mode static-gnu, gfortran,
# on the CPU), compiles scripts/gallery_zorder.f90 against it and runs it: the program prints the morton2D codes of an
# 8 x 8 grid, the cells and points demorton2D and demorton3D decode from the codes 0 to 63, and morton3D of one point.
# scripts/zorder_svg.py draws three images from that output, in the documentation's colours (light and dark): the 2-D
# curve, the 3-D curve and the bits of the three indexes interleaved into the code. Running it twice gives the same
# bytes.
#
# Usage: bash scripts/gallery.sh      (FC=/path/to/gfortran: another gfortran)
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
gallery=$root/docs/public/gallery
fc=${FC:-gfortran}
export CUDA_VISIBLE_DEVICES= # the gallery is a CPU run
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$root/fobos" "$root/src" "$work"
rm -rf "$work/src/third_party"/*
(
  cd "$work"
  fobis fetch > fetch.log 2>&1 || { cat fetch.log; exit 1; }
  fobis build --mode static-gnu > build.log 2>&1 || { cat build.log; exit 1; }
  "$fc" -O2 -I static/mod "$root/scripts/gallery_zorder.f90" static/libmortif.a -o gallery_zorder
  ./gallery_zorder > zorder.txt
)
mkdir -p "$gallery"
rm -f -- "$gallery"/*.svg
python3 "$root/scripts/zorder_svg.py" --theme light "$work/zorder.txt" "$gallery"
python3 "$root/scripts/zorder_svg.py" --theme dark "$work/zorder.txt" "$gallery"
echo "gallery: $(ls "$gallery"/*.svg | wc -l) images in docs/public/gallery"
