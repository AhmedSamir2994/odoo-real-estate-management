# 🏠 Odoo Real Estate Management Module

## 📌 Overview
The **Real Estate Management Module** is a custom-built Odoo application that manages real estate properties from creation to selling/closing.  
It is designed to demonstrate practical Odoo development concepts including ORM models, business logic, workflows, views, automation, and reporting.

This module is suitable for learning, demonstration, and extension into a production-ready real estate system.

---

## ⚙️ Features

### 🔹 Property Management
- Create and manage real estate properties
- Track property availability and expected selling dates
- Manage prices (expected vs selling) with automatic difference calculation
- Property states workflow:
  - Draft
  - Pending
  - Sold
  - Closed

### 🔹 Owners & Clients
- Owner management with address and phone details
- Client handling
- Property ownership relations

### 🔹 Tags & Classification
- Tagging system using Many2many relationships
- Filter and group properties using tags

### 🔹 Business Logic & Automation
- Python and SQL constraints
- Automated checks for late properties
- Computed fields using `@api.depends`
- Validation using `@api.constrains`
- Onchange logic
- Automated server actions

### 🔹 Advanced Odoo Features
- Chatter integration (`mail.thread`, `mail.activity.mixin`)
- Workflow action buttons
- Archiving and unarchiving records
- One2many property lines (areas & descriptions)
- Model inheritance
- CRUD operations override (Create, Read, Update, Delete)

### 🔹 Views & UI
- Form View
- Tree View
- Search View
- Filters and Group By options
- Custom icons
- User-friendly interface

### 🔹 Reporting
- Custom report for real estate properties

---

## 🧱 Models Structure

| Model Name        | Description |
|------------------|-------------|
| `property`       | Main property model |
| `property.line` | Property areas/details |
| `owner`          | Property owner |
| `client`         | Client information |
| `tag`            | Property tags |
| `sale.order`    | Integration with sales |
| `res.partner`   | Odoo partner inheritance |

---

## 🧠 Property Model Highlights

- Computed Fields (price difference)
- SQL Constraint (unique property name)
- Python Validation (bedrooms > 0)
- State management using action buttons
- Related fields (owner address & phone)
- Automated late property detection

---

## 🖥️ Technical Stack
- **Odoo Framework**
- **Python (ORM, decorators, validations)**
- **XML (Views, Actions, Reports)**
- **PostgreSQL (Constraints)**

