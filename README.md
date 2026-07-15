# Latency & Jitter Map: Global OS Pinger 

### Petre Emilia

## Project Overview

This project is a multi-language, distributed telemetry system designed to measure network latency and jitter across global geographic locations from the Operating System level. It demonstrates advanced OS concepts by utilizing a three-tier architecture:

1. **C Backend (The OS Engine):** Handles low-level operating interfaces, process/thread management, and virtual memory mapping to execute and record network diagnostics.
2. **Python Middleware (The Local Node):** Provides an Object-Oriented Graphical User Interface (GUI) to manage the C engine, process the generated memory-mapped data, automate local file archiving, and transmit data over a network protocol.
3. **Django Frontend (The Global Dashboard):** Acts as the central web receiver, storing incoming node data into a relational database and rendering a live HTML visualization map.

---

## Fulfillment of OS2 Requirements

This project was explicitly designed to implement the following core syllabus concepts:

### 1. C Programming (Low-Level OS Operations)
* **Process Management:** Utilizes the POSIX `<pthread.h>` library to spawn concurrent threads (`pthread_create`), allowing the system to target multiple global IP addresses simultaneously.
* **Process Communication (IPC):** Utilizes pipes (`popen`, `fork`) to spawn child processes that execute the native Linux `ping` utility, capturing standard output directly back into the main process buffer.
* **Virtual Memory:** Utilizes `<sys/mman.h>` (`mmap`, `msync`) to map the text log file directly into RAM. This bypasses standard file I/O libraries, allowing the program to write to the hard drive at high speeds by directly altering virtual memory.
* **Memory Allocation:** Utilizes dynamic memory allocation (`malloc`, `free`) to safely construct data buffers for each thread.
* **Makefiles:** The C environment is managed and compiled using a strict `Makefile`.
* **Security & Permissions:** Executing raw network sockets and mapping system memory requires strict OS-level permissions (handled natively within the Linux execution context).

### 2. Python Programming (Middleware & GUI)
* **Object-Oriented Programming (OOP):** The entire application is encapsulated within the `NodeManagerApp` class.
* **Graphical Interface:** Utilizes the `Tkinter` library to build a desktop control panel with real-time console feedback.
* **Managing Files and Folders:** Utilizes `os` and `shutil` libraries to dynamically generate a dated directory structure and archive the local log files produced by the C engine upon completion.

### 3. Web Frameworks & General Concepts
* **Django:** Implements a full Model-View-Template (MVT) architecture to receive REST API POST requests from the Python node, save them via an SQLite database, and dynamically render an HTML dashboard.
* **Virtualization:** The core C engine and data processors are executed inside a virtualized Linux kernel (WSL - Windows Subsystem for Linux) running on top of a Windows host.
* **File Systems (EXT3/EXT4, NTFS):** Demonstrates cross-filesystem compatibility. The C program executes and writes memory-mapped files on a virtualized Linux `EXT4` partition, which is then read and displayed on the host machine's `NTFS` graphical desktop.

---

## System Prerequisites

To run this architecture, your system must have the following installed:
* **Linux Environment:** Ubuntu/Debian (or WSL on a Windows host)
* **C Compiler:** `gcc` and `make`
* **Python:** Python 3.12+ 
* **Python Packages:** `tkinter`, `venv`, `requests`, `django`

---

## Step-by-Step Setup & Execution Guide

Follow these exact steps to launch the distributed system. You will need to open **two separate terminal windows** (or tabs) within your Linux environment.

### Step 1: Start the Django Web Server (Terminal 1)
First, we must start the central database and API receiver so it is ready to accept data from the local node.

1. Navigate to the frontend directory:
   cd os2_latency_map/django_frontend
2. Activate the virtual environment:
    source venv/bin/activate
3. Start the Django development server:
    python manage.py runserver

*(Leave this terminal running. The server is now listening on `http://127.0.0.1:8000/`)*

### Step 2: Compile the OS Engine (Terminal 2)
In a new terminal window, compile the low-level C code.

1. Navigate to the C backend directory:
   cd os2_latency_map/c_backend
2. Compile using the Makefile:
    make

### Step 3: Launch the Local Node Manager (Terminal 2)
With the C code compiled and the Django server listening, launch the Python GUI to orchestrate the system.

1. Navigate to the Python directory:
   cd ../python_middleware
2. Run the Tkinter application:
    python3 manager.py

### Step 4: Execute and Monitor
1. Click the **"Execute C Backend"** button in the Python GUI window.
2. Watch the Tkinter console as it spawns the OS processes, extracts the virtual memory logs, archives the local files, and transmits the network payload.
3. Open a web browser and navigate to `http://127.0.0.1:8000/` to view the live Latency & Jitter map.