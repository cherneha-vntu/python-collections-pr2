# Practical Work 2: Collections in Python

This project is a practical work for the "Object-Oriented Programming" course.

## Description

The main objective of this practice is to learn how to create and use lists, tuples, and sets, as well as how to add, remove, and modify their elements.

## Programs Included

### 1. Working with Lists (`task1.py`)
Creates a list of numbers from 1 to 5. The `append(6)` method adds a six to the end. The `pop(0)` method removes the element at index 0 (which is the first element — one). Alternatively, `del my_list[0]` could be used.

### 2. Working with Tuples (`task2.py`)
Tuples in Python are **immutable**. Therefore, directly adding 'orange' to it is impossible. The program first converts the tuple into a list using `list()`, adds the element using `append()`, and then converts it back into a tuple using `tuple()`.

### 3. Working with Sets (`task3.py`)
Creates a set (`set`). New elements are added using the `add()` method. An element is removed using the `remove()` method. It is important to remember that sets do not have indices and do not preserve order, and the `remove()` method will throw an error if such an element does not exist (unlike the `discard()` method).

## How to Compile and Run

Ensure you have Python 3 installed on your system. You can run any of the scripts directly from the terminal:

```bash
python3 task1.py
```

## Example Usage

**Task 1 (`task1.py`)**
```text
$ python3 task1.py
[2, 3, 4, 5, 6]
```

![Task 1 execution demonstration](screenshot1.png)

**Task 2 (`task2.py`)**
```text
$ python3 task2.py
('apple', 'banana', 'cherry', 'orange')
```

![Task 2 execution demonstration](screenshot2.png)

**Task 3 (`task3.py`)**
```text
$ python3 task3.py
{1, 3, 4}
```

![Task 3 execution demonstration](screenshot3.png)

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.
