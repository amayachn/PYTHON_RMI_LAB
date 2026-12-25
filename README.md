# Python RMI Lab – Pyro5 Distributed System

## Project Overview

This project is a Python-based implementation of a Java Remote Method Invocation (RMI) system using Pyro5 (Python Remote Objects).

It demonstrates distributed object communication between a client and a server. The server creates and registers four product objects, while the client remotely accesses their methods to retrieve product information.

## Technologies Used

- Python 3.14.7
- Pyro5 5.17
- Pyro5 Name Server
- Visual Studio Code

## Project Structure

```text
PYTHON_RMI_LAB/
│
├── product.py
├── server.py
├── client.py
└── README.md
```

## Product Information

| Registry Name | Product Name | Description | Price |
|---|---|---|---:|
| laptop | Laptop | Lenovo laptop | 800000.0 |
| ram | Mobile | MI 9 mobile | 24000.0 |
| bag | Bag | Branded bag | 800.0 |
| charger | Charger | MI Charger | 230.0 |

## Installation

1. Install Python.
2. Install Pyro5 using:

```bash
python -m pip install Pyro5
```

## How to Run the Project

### Step 1: Start the Pyro5 Name Server

Open the first terminal and execute:

```bash
python -m Pyro5.nameserver
```

The Name Server runs on localhost port 9090 by default.

### Step 2: Start the Product Server

Open a second terminal in the project directory and execute:

```bash
python server.py
```

The server creates four product objects and registers them with the Pyro5 Name Server.

### Step 3: Run the Client

Open a third terminal in the project directory and execute:

```bash
python client.py
```

The client connects to the Name Server, looks up all four registered products, and remotely invokes their methods.

## Remote Methods

The ProductImpl class provides three remote methods:

- `getName()` – Returns the product name.
- `getDescription()` – Returns the product description.
- `getPrice()` – Returns the product price.

## Expected Output

```text
Product Registry: laptop
Name: Laptop
Description: Lenovo laptop
Price: 800000.0

Product Registry: ram
Name: Mobile
Description: MI 9 mobile
Price: 24000.0

Product Registry: bag
Name: Bag
Description: Branded bag
Price: 800.0

Product Registry: charger
Name: Charger
Description: MI Charger
Price: 230.0
```

## Java RMI to Python Pyro5 Mapping

| Java RMI Component | Python Pyro5 Equivalent |
|---|---|
| Product.java | product.py |
| ProductImpl.java | ProductImpl class in server.py |
| Server.java | server.py |
| Client.java | client.py |
| RMI Registry | Pyro5 Name Server |
| registry.bind() | Name Server register() |
| registry.lookup() | Name Server lookup() |
| Remote Method Invocation | Pyro5 remote method calls |

## Conclusion

The project successfully demonstrates a distributed system using Python and Pyro5. The client can communicate with the server, access remotely registered product objects, and retrieve their information through remote method calls.

All four products were successfully registered and tested.
