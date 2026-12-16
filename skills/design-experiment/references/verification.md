# Runtime verification

Use native checks if they exist. Otherwise adapt the sibling scripts/verify_run.py in the project with tests when implementation is authorized. Keep the approved fields independently reviewed, versioned and read-only to the runner. Do not silently regenerate them from execution. Example approved JSON for a particular pinned environment (check the class path for your version):

```json
{"estimator":"xgboost.sklearn.XGBClassifier","seed":42}
```

Call in the training process immediately before fitting, after resolving wrappers and fallbacks.

```python
import json
from pathlib import Path
from verify_run import verify, identity

def checked_fit(model, X, y, approved_path):
    approved = json.loads(Path(approved_path).read_text())
    if not approved.get("estimator"):
        raise ValueError("Missing approved estimator")
    observed = {"estimator": identity(model),
                "seed": model.get_params()["random_state"]}
    verify(approved, observed)
    return model.fit(X, y)
```

For pipelines inspect the fitted component too. Verify the exact data IDs actually consumed and the callable used to score predictions. Save a stable digest of sorted split membership (include roles and duplicates), dataset version, evaluation parameters, library versions, seeds, git revision plus dirty diff hash and tracker run ID. Store any patch privately for reconstruction. Exclude secrets and raw identifying records. Record errors and nonzero exits. Repeat the comparison at evaluation and before reporting. Never catch a mismatch and continue.

For offline comparison use `python3 verify_run.py approved.json observed.json`. Dictionaries constrain a subset, lists require order and length, scalar types must match. Extra observed keys are allowed. The helper checks only supplied fields. It cannot verify the origin of metadata, prevent code bypass, or validate scientific design. Enforce required fields in the project runner and protect its tests in review or CI.
