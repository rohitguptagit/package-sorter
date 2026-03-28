# Package Sorter

A robotic arm dispatch function that sorts packages into the correct stack based on their volume and mass.

## Rules

| Stack        | Condition                          |
|--------------|------------------------------------|
| **STANDARD** | Neither bulky nor heavy            |
| **SPECIAL**  | Either bulky or heavy (not both)   |
| **REJECTED** | Both bulky **and** heavy           |

- **Bulky**: volume >= 1,000,000 cm³ *or* any single dimension >= 150 cm.
- **Heavy**: mass >= 20 kg.

## Usage

```python
from sort import sort

sort(100, 100, 100, 20)  # => "REJECTED"
sort(150, 1, 1, 5)       # => "SPECIAL"
sort(10, 10, 10, 5)      # => "STANDARD"
```

## Running Tests

```bash
pip install pytest
pytest test_sort.py -v
```
