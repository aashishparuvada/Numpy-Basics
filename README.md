# NumPy Basics

This repository is a beginner-friendly guide to learning **NumPy**, one of the most widely used libraries in Python for numerical computing.  
Each script inside the `concepts/` folder covers a single concept with simple, clear examples.

---

## 📂 Repository Structure

```
concepts/
│── 01_ndarrays.py                # Introduction to NumPy arrays
│── 02_slicing.py                 # Array slicing and indexing
│── 03_scalar_arithmetic.py       # Arithmetic operations with scalars
│── 04_vectorized_math_functions.py # Vectorized math operations
│── 05_broadcasting.py            # Broadcasting rules and examples
│── 06_aggregate_functions.py     # Aggregate functions (sum, mean, etc.)
│── 07_filtering.py               # Boolean indexing and filtering
│── 08_random_method.py           # Random number generation with NumPy
│
├── main.py                       # Entry point (can be extended for demos)
├── pyproject.toml                # Project dependencies/config
├── .python-version               # Python version used
├── .gitignore                    # Git ignored files
├── uv.lock                       # Lock file for dependencies
└── README.md                     # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/numpy-basics.git
cd numpy-basics
```

### 2. Sync Dependencies (using [uv](https://docs.astral.sh/uv/))

```bash
uv sync
```

---

## 📘 Concepts Covered

1. **NumPy Arrays** – Creating and understanding `ndarray` objects.
2. **Slicing** – Accessing and modifying parts of arrays.
3. **Scalar Arithmetic** – Performing arithmetic with scalars and arrays.
4. **Vectorized Math Functions** – Using NumPy’s built-in math functions.
5. **Broadcasting** – Working with arrays of different shapes.
6. **Aggregate Functions** – Applying operations like sum, mean, max, etc.
7. **Filtering** – Boolean indexing and conditional filtering.
8. **Random Methods** – Generating random numbers and distributions.

---

## ▶️ Running the Examples

You can run each file separately to explore individual concepts:

```bash
cd concepts
uv run 01_ndarrays.py
uv run 02_slicing.py
...
```

---

## 🛠 Requirements

* Python 3.10+
* NumPy

(Dependencies are managed via `pyproject.toml` and `uv.lock`.)

---

## 📚 Learning Resource

This repo is designed as a **step-by-step hands-on guide** for beginners.
Feel free to modify the scripts, play with arrays, and try new examples!

---

## 🤝 Contributing

Contributions are welcome! If you’d like to add new concepts or improve examples:

1. Fork the repo
2. Create a new branch
3. Submit a PR

---

## 📜 License

This project is licensed under the MIT License.

```
