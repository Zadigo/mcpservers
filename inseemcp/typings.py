from collections.abc import Sequence
from typing import Any

type TypeDataReturn[T = dict[str, Any]] = T | Sequence[T] | None
