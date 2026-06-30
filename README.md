<div align="center">

# 📇 Phone Directory System

**A Python console application for contact management, with role-based access for admins and guests.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![OOP](https://img.shields.io/badge/paradigm-OOP-blue)
![No Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

</div>

---

## 📖 Overview

**Phone Directory System** is a command-line contact management application built with object-oriented Python. It supports full CRUD operations (add, view, search, update, delete) behind a simple authentication layer, with a separate read-only search mode for unauthenticated guests.

## ✨ Features

- **Role-based access** | an `Admin Dashboard` (requires login) for full CRUD access, and a `Guest Mode` for phone-number search only
- **Full CRUD operations** | add, display all, search, update, and delete contacts, all driven by an interactive console menu
- **Field-level update menu** | when updating a contact, the admin can choose to edit a single field (name, age, address, ID number) or all fields at once
- **Input validation**
  - Phone numbers must start with `059`, be exactly 10 digits, and contain only numbers
  - National ID numbers must be exactly 9 digits
  - Duplicate phone numbers are rejected on contact creation
- **In-memory contact storage** | contacts are held in a `PhoneDirectory` instance for the duration of the session (no external database)

## 🛠️ Tech Stack

- **Python 3** | standard library only, no third-party packages
- **Object-Oriented Design** | three core classes:
  - `Contact` | represents a single contact record and its display logic
  - `PhoneDirectory` | manages the contact collection and all CRUD/validation logic
  - `LoginSystem` | handles admin authentication

## 🚀 Getting Started

```bash
git clone https://github.com/ahmedfarani/Phone-Directory.git
cd Phone-Directory
python Phone-Directory.py
```

No external dependencies are required | only a standard Python 3 installation.

### Usage

On launch, you'll be presented with three options:

```
1. Admin Dashboard      → requires login, full CRUD access
2. Search (Guest Mode)  → search by phone number, no login required
3. Exit
```

> **Note:** Admin credentials are hardcoded in `LoginSystem` for demonstration purposes (`username: ahmed`, `password: 2352`). In a production system, credentials would be externalized and hashed.

## 📁 Project Structure

```
Phone-Directory/
└── Phone-Directory.py   # All application logic: Contact, PhoneDirectory, LoginSystem, main()
```

## 📜 License

This project is open source and available for personal or educational use.

---

<div align="center">

Built by **Ahmed Farani**

</div>
