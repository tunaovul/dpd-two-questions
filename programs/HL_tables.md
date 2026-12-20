# Signature tables for the family H_L, copied from the working notes. p481_families.py reads them as claims to compare with BFS.

Bulk columns 3 <= k <= L-3:

| type | sig |
|---|---|
| even k, s_k (marker) | {0,2,3,4,5} |
| even k, a_k | {1,3,4,5} |
| even k, b_k (marker) | {0,2,4,5} |
| even k, copy s_k* | {2,3,4,5} |
| even k, copy b_k* | {2,4,5} |
| odd k, s_k | {1,2,3,4,5} |
| odd k, a_k (marker) | {0,1,2,4,5} |
| odd k, b_k (marker) | {0,1,3,5} |
| odd k, copy a_k* | {1,2,4,5} |
| odd k, copy b_k* | {1,2,3,5} |

End columns:

| vertex | sig | top | gap |
|---|---|---|---|
| s_0 | {1,4,5} | L+2 | no |
| a_0 (marker) | {0,5} | L+3 | no |
| a_0* | {2,5} | L+3 | no |
| b_0 | {1} | L+4 | no |
| s_1, s_2 | {2,3,4,5} | L+1, L | no |
| a_1, a_2 | {3,4,5} | L+2, L+1 | no |
| b_1, b_2 | {4,5} | L+3, L+2 | no |
| s_(L-2) | {2,3,4,5} (L even), {1,2,3,4,5} (L odd) | L-1 | yes |
| a_(L-2) | {3,4,5} (L even), {2,3,4,5} (L odd) | L | yes |
| b_(L-2) | {4,5} (L even), {3,4,5} (L odd) | L+1 | yes |
| s_(L-1) | {1,2,3,4,5} | L | yes |
| a_(L-1) (marker) | {0,2,3,4,5} | L+1 | yes |
| a_(L-1)* | {2,3,4,5} | L+1 | yes |
| b_(L-1) | {1,3,4,5} | L+2 | yes |
| s_L (marker) | {0,1,2,4,5} (L even), {0,1,2,3,5} (L odd) | L+1 | yes |
| a_L (marker) | {0,1,3,5} (L even), {0,1,3,4} (L odd) | L+2 | yes |
| b_L (marker) | {0,1,2,4} (L even), {0,1,2,4,5} (L odd) | L+3 | yes |
| s_L* | {1,2,4,5} (L even), {1,2,3,5} (L odd) | L+1 | yes |
| a_L* | {1,2,3,5} (L even), {1,2,3,4} (L odd) | L+2 | yes |
| b_L* | {1,2,4} (L even), {1,2,4,5} (L odd) | L+3 | yes |

