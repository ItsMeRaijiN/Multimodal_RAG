"""Interfejs EmbeddingStrategy (typing.Protocol): embed_text / embed_image / score.

Abstrakcja obejmuje nie tylko liczenie embeddingu, ale i liczenie podobieństwa:
CLIP/SigLIP są single-vector (cosinus jednego wektora), ColPali jest multi-vector
late interaction (macierz wektorów patchów, scoring MaxSim).
"""
