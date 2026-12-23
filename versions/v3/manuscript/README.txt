Non-transitive factors of least order for the problem of Akbari, Elahimanesh and Miraftab
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is part of note.tex. The manuscript contains the complete
proof, including minimality and the automorphism group calculation.

Run python3 check.py with Python 3.9 or later. It checks the two simple
4-regular graphs, all entries of the integer matrix product, four closed
walk counts and both full automorphism groups. In the program, E, A, D
and L act by xor with 0, 1, 2 and 3 respectively.

The Lean declaration NontransitiveFactors.result establishes existence
and non-transitivity on 17 vertices. Its source is
https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S3/Combinatorics/Graph/AdjacencyProduct/NontransitiveFactors.lean
