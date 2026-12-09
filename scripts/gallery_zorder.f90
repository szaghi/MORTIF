!< The data of the gallery of the landing pages: Morton codes computed by MORTIF, printed one record per line.
program gallery_zorder
!< The data of the gallery of the landing pages: Morton codes computed by MORTIF, printed one record per line.
!<
!< scripts/gallery.sh builds this program against the library and scripts/zorder_svg.py draws its output:
!<
!<+ `cell2d i j code`: `morton2D` of every cell of an 8 x 8 grid;
!<+ `path2d code i j`: `demorton2D` of the codes 0 to 63, the cells in the order of their codes;
!<+ `path3d code i j k`: `demorton3D` of the codes 0 to 63, the points of a 4 x 4 x 4 grid in the order of their codes;
!<+ `bits3d i j k code di dj dk`: `morton3D` of one point and `demorton3D` of its code.
use, intrinsic :: iso_fortran_env, only : int32, int64
use mortif
implicit none
integer(int32), parameter :: n2 = 8         !< Cells per side of the 2-D grid.
integer(int32), parameter :: n3 = 4         !< Points per side of the 3-D grid.
integer(int32)            :: ci(n2*n2)      !< I index of the cells, row after row.
integer(int32)            :: cj(n2*n2)      !< J index of the cells, row after row.
integer(int64)            :: codes(n2*n2)   !< Morton codes: of the cells, then 0 to 63.
integer(int32)            :: di(n2*n2)      !< Decoded I indexes.
integer(int32)            :: dj(n2*n2)      !< Decoded J indexes.
integer(int32)            :: dk(n3*n3*n3)   !< Decoded K indexes.
integer(int32)            :: i, j, k        !< One point.
integer(int64)            :: code           !< Its code.
integer(int32)            :: c              !< Counter.

ci = [((i, i=0, n2 - 1), j=0, n2 - 1)]
cj = [((j, i=0, n2 - 1), j=0, n2 - 1)]
codes = morton2D(i=ci, j=cj) ! elemental: the whole grid in one call
do c=1, n2*n2
  print '(A,3(1X,I0))', 'cell2d', ci(c), cj(c), codes(c)
enddo

codes = [(int(c, int64), c=0, n2*n2 - 1)]
call demorton2D(code=codes, i=di, j=dj)
do c=1, n2*n2
  print '(A,3(1X,I0))', 'path2d', codes(c), di(c), dj(c)
enddo

call demorton3D(code=codes, i=di, j=dj, k=dk)
do c=1, n3*n3*n3
  print '(A,4(1X,I0))', 'path3d', codes(c), di(c), dj(c), dk(c)
enddo

i = 5 ; j = 3 ; k = 6
code = morton3D(i=i, j=j, k=k)
call demorton3D(code=code, i=di(1), j=dj(1), k=dk(1))
print '(A,7(1X,I0))', 'bits3d', i, j, k, code, di(1), dj(1), dk(1)
endprogram gallery_zorder
