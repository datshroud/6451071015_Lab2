"""Đọc bốn tệp MNIST từ đường dẫn của giảng viên trong Link dataset bài 7.txt."""
from pathlib import Path
import gzip
import numpy as np

def doc_mnist():
    def doc_cap(prefix, n):
        def read(name, kind, shape):
            file = Path("data/mnist") / f"{prefix}-{name}-idx{kind}-ubyte.gz"
            with gzip.open(file, "rb") as stream:
                header = np.frombuffer(stream.read(4*(kind+1)), dtype=">u4")
                if header.tolist() != [2048 + kind, *shape]:
                    raise ValueError(f"Sai tiêu đề IDX ở {file}")
                return np.frombuffer(stream.read(), dtype="uint8").reshape(shape)
        return read("images", 3, (n, 28, 28)), read("labels", 1, (n,))
    return doc_cap("train", 60000), doc_cap("t10k", 10000)
