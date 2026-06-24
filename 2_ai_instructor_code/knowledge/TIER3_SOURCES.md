# Tier-3 Background Corpus (THA textbooks)

The Tier-3 retrieval level (`lvl2`) is built from **copyrighted orthopedic-surgery
textbooks**. We **cannot redistribute** these sources or any text/vector index
derived from them. To reproduce the Tier-3 index, obtain the books below, convert
them to a single UTF-8 text file, and build the index as described in the main
[README](../README.md).

## Sources used in the paper

These correspond to the expert-recommended THA references cited in the paper
(reference numbers refer to the published bibliography):

- [3]  Bagaria, V. *Total Hip Replacement: An Overview* (2018).
- [10] Knahr, K. (ed.) *Tribology in Total Hip Arthroplasty*. Springer (2011).
- [11] Knahr, K. (ed.) *Total Hip Arthroplasty: Wear Behaviour of Different Articulations*. Springer (2012).
- [20] Puhl, W., Bentley, G., Günther, K.P. (eds.) *Total Hip Arthroplasty*.
- [23] Sharma, M. (ed.) *Knee Arthroplasty: New and Future Directions*. Springer Nature (2022).

> Please verify the exact editions/ISBNs you used and confirm the final
> reference list matches the camera-ready paper before publishing this file.

## Reconstructing the corpus

1. Obtain the PDFs of the books above (institutional/library access).
2. Extract text with `PDFtoText.py` (PyMuPDF) and merge with `MergeTexts.py`
   into a single file, e.g. `PDFtoText_out/THA_Literature.txt`.
3. Run `Database2VectorBase.py` — the `lvl2` section will pick up that file and
   build `VectorDatabase5_short/lvl2`.

The Tier-2 simulator-guidance source (`Hand_Crafted_Guideline/`) **is** included,
so the `lvl1` index can be built and the system run end-to-end without the
copyrighted corpus (Tier-3 queries will simply abstain when no evidence is found).
