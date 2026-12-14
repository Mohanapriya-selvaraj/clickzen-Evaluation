# ClickZen – ERPNext Custom Rental Management System

## About the Project

ClickZen is a photography equipment sales and rental management system developed using **Frappe Framework and ERPNext**.

The business focuses on selling and renting photography equipment, including cameras, lenses, and accessories.

The project uses standard ERPNext modules for core business operations and extends ERPNext with a custom Rental Management application to handle equipment reservations, rentals, checkouts, returns, overdue tracking, and customer notifications.

## Business Operations

- Sales of photography equipment.
- Purchasing equipment and materials from suppliers.
- Manufacturing photography equipment kits.
- Renting photography equipment to customers.
- Tracking equipment availability and rental status.
- Managing rental payments, security deposits, overdue charges, and damage charges.

## 1. Standard ERPNext Modules Used

The following standard ERPNext modules are used for regular business operations.

### Sales Management
- Customer management.
- Item and pricing management.
- Sales Orders.
- Sales Invoices.
- Sales transactions and payment processing.

### Purchase Management
- Supplier management.
- Purchase Orders.
- Purchase Receipts.
- Purchase Invoices.
- Purchase transactions and stock updates.

### Manufacturing
- Bill of Materials (BOM).
- Work Orders.
- Manufacturing operations.
- Job Cards.
- Finished product assembly.

**Example manufactured products:**
- Photography Starter Kit.
- Camera Cleaning Kit.

Standard ERPNext Stock functionality is also used for item and inventory management, including Serial Number tracking.

## 2. Customizations to Standard ERPNext

Existing ERPNext DocTypes are extended with custom fields and server-side validations to support rental operations.

### Item Customization

Custom fields are added to the standard Item DocType:

- **Allow Rental:** Identifies whether an item can be rented.
- **Rent Per Day:** Defines the daily rental price.

Additional validation ensures that rental-enabled items have a valid rental price.

### Serial No Customization

A custom rental status field is added to the standard Serial No DocType.

- Tracks the availability of individual equipment units.
- Maintains rental-related equipment status.
- Supports equipment allocation and return operations.

### Frappe Hooks and Validations

Server-side validation logic is implemented using Frappe document events and hooks.

- Validates rental-related business rules.
- Checks item rental eligibility.
- Validates equipment availability.
- Prevents conflicting rental reservations.
- Maintains equipment status during rental operations.

## 3. Custom Rental Management Module

A dedicated application named **ClickZen Rental** is developed using the Frappe Framework.

Unlike the standard ERPNext modules, this is a custom-built module designed specifically for the equipment rental business.

### Custom DocTypes

The Rental Management module contains three DocTypes.

#### 1. Rental Booking

The main DocType used to manage customer rental bookings.

Features:
- Customer selection.
- Rental start and end dates.
- Rental item details.
- Serial Number allocation.
- Rental duration calculation.
- Rental amount calculation.
- Security deposit management.
- Checkout and check-in details.
- Overdue and damage charge calculations.
- Rental status tracking.

#### 2. Rental Booking Item

A Child Table DocType used inside Rental Booking to manage multiple rental items in a single booking.

Features:
- Item selection.
- Item details.
- Serial Number selection.
- Daily rental price.
- Rental item information.

#### 3. Rental Settings

A Single DocType used to configure rental business rules.

Settings include:
- Rental Warehouse.
- Rental Price List.
- Minimum Rental Days.
- Grace Period.
- Overdue Charge Type.
- Overdue Charges.
- Security Deposit Requirements.
- Default Security Deposit.

### Checkout and Check-in Dialog Boxes

Custom dialog boxes are implemented within the Rental Booking form to handle equipment checkout and check-in operations.

**Checkout:**
- Select and confirm rental equipment.
- Record equipment condition before renting.
- Update checkout details.
- Change the rental status.

**Check-in:**
- Record returned equipment condition.
- Capture return details.
- Calculate overdue charges.
- Calculate applicable damage charges.
- Update rental status.

These operations are integrated into the Rental Booking workflow.

### Rental Status Management

Custom status management controls the rental lifecycle.

**Rental Booking Workflow:**

`Draft → Submitted → Checked Out → Payment Pending → Completed`

**Serial Number Status:**

`Available → Reserved → Checked Out → Available`

The system also handles cancellation and equipment availability updates.

### Background Jobs and Rental Notifications

Background jobs are implemented using Frappe's background job functionality.

They handle:
- Sending rental reminder notifications to customers.
- Notifying customers about upcoming rental due dates.
- Automatic rental status updates based on rental dates.
- Scheduled rental-related processing.

This reduces the need for manual monitoring of rental bookings.

### Overdue Booking Script Report

A custom Script Report is developed to identify and monitor overdue rental bookings.

The report helps users:
- Identify overdue bookings.
- View customer and booking details.
- Check rental due dates.
- Monitor overdue rental equipment.
- Track overdue rental charges.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Frappe Framework | Custom application development |
| ERPNext | Core ERP business operations |
| Python | Server-side logic, validations, background jobs and reports |
| JavaScript | Client-side scripting and dialog boxes |
| MariaDB | Database |
| Redis | Caching and background job queue |
| HTML and CSS | User interface development |

## 5. Project Architecture

The project follows a standard ERPNext extension approach.

- Reuses standard ERPNext modules for Sales, Purchase, and Manufacturing.
- Extends standard Item and Serial No DocTypes using custom fields.
- Uses Frappe hooks for server-side validations and document events.
- Implements a dedicated Rental Management module using custom DocTypes.
- Uses JavaScript dialogs for checkout and check-in operations.
- Uses background jobs for notifications and scheduled status updates.
- Uses Script Reports for overdue booking analysis.

## 6. Project Folder Structure

```text
clickzen_rental/
│
├── clickzen_rental/
│   │
│   ├── doctype/
│   │   ├── rental_booking/
│   │   │   ├── rental_booking.json
│   │   │   ├── rental_booking.py
│   │   │   └── rental_booking.js
│   │   │
│   │   ├── rental_booking_item/
│   │   │   └── rental_booking_item.json
│   │   │
│   │   └── rental_settings/
│   │       ├── rental_settings.json
│   │       └── rental_settings.py
│   │
│   ├── report/
│   │   └── overdue_booking/
│   │       ├── overdue_booking.json
│   │       ├── overdue_booking.py
│   │       └── overdue_booking.js
│   │
│   ├── hooks.py
│   ├── modules.txt
│   └── __init__.py
│
├── README.md
├── pyproject.toml
└── ...
```

## 7. Installation

**Requirements:** Frappe Framework v16 and ERPNext v16.

```bash
bench get-app <repository-url>
bench --site <site-name> install-app clickzen_rental
bench --site <site-name> migrate
bench build --app clickzen_rental
```

## 8. Project Objective

The objective of ClickZen is to demonstrate how standard ERPNext functionality can be extended using the Frappe Framework to meet specific business requirements.

The project demonstrates practical implementation of ERPNext customization concepts, including:

- Standard ERPNext module utilization.
- Custom Fields and DocType customization.
- Frappe Hooks and document events.
- Custom DocTypes and Child Tables.
- Client-side scripting and dialog boxes.
- Server-side business validations.
- Background Jobs and scheduled tasks.
- Script Reports.
- Rental lifecycle and status management.

---

**Project Name:** ClickZen

**Custom Application:** ClickZen Rental

**Framework:** Frappe Framework

**ERP Platform:** ERPNext v16

**Development Focus:** ERPNext Customization, Rental Management, Business Workflow Automation, Background Jobs, and Reporting.