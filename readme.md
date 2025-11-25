# 🚀 NNH VPS Pulse: Real-time Server Monitoring for Discord

Welcome to **NNH VPS Server Status**, the official server monitoring bot for No Name Hosting! This powerful Discord bot provides your community with transparent, real-time insights into your Virtual Private Server's performance directly within your Discord server. Keep everyone informed with dynamic updates on CPU, RAM, Disk usage, and server uptime.

---

## ✨ Features

*   **Real-time Metrics:** Displays current CPU, RAM, and Disk utilization, alongside server uptime.
*   **Dynamic Progress Bars:** Easy-to-read visual bars for resource consumption.
*   **Intelligent Alerts:** The status embed changes color based on resource load – Green for healthy, Orange for elevated usage, and Red for critical levels.
*   **Automated Updates:** Configurable update interval ensures your status message is always fresh.
*   **Dedicated Status Channel:** Posts and maintains a single, editable message in a channel of your choice.
*   **Simple Management Commands:** Easily start, stop, or refresh the status display with Discord commands.

---

## 💡 Why NNH VPS Pulse?

At NNH, we believe in empowering our users with full transparency. NNH VPS Pulse removes the guesswork, providing immediate, digestible information about your server's health. Whether you're hosting a game, a website, or an application, your community and team will always be in the loop.

---

## 🛠️ Setup & Installation

Follow these steps to get your NNH VPS Pulse bot up and running in your Discord server.

### Prerequisites

*   **Python 3.8+** installed on your VPS.
*   `pip` (Python package installer).
*   A **Discord Bot Token** (from the [Discord Developer Portal](https://discord.com/developers/applications)).
*   The **Channel ID** where you want the status messages to appear.
*   `psutil` library (for system monitoring).

### Installation Steps

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/LavaDev-Inc/nnh-status.git
    cd nnh-status
    ```

2.  **Install Dependencies:**
    Since there isn't a `requirements.txt` file, you will need to install the necessary libraries manually.
    ```bash
    pip install discord.py psutil
    ```
    *(**Note:** It is highly recommended to create a `requirements.txt` file for easier dependency management by running `pip freeze > requirements.txt` after installing the dependencies.)*

3.  **Create Your Discord Bot:**
    *   Go to the [Discord Developer Portal](https://discord.com/developers/applications).
    *   Click "New Application", give it a name (e.g., `NNH VPS Pulse`).
    *   Navigate to "Bot" on the left sidebar and click "Add Bot".
    *   Under "Privileged Gateway Intents", enable **`Message Content Intent`**.
    *   Copy your **Bot Token**.

4.  **Configure the Bot:**
    *   Open the `main.py` file.
    *   Replace `'YOUR_BOT_TOKEN'` with your actual bot token.
    *   Replace `YOUR_CHANNEL_ID` with the integer ID of your desired Discord channel.
    *   (Optional) Adjust `UPDATE_INTERVAL_SECONDS` (default is 120 seconds / 2 minutes).

    ```python
    TOKEN = 'YOUR_BOT_TOKEN' # <-- PASTE YOUR BOT TOKEN HERE
    STATUS_CHANNEL_ID = YOUR_CHANNEL_ID # <-- PASTE YOUR CHANNEL ID HERE (e.g., 123456789012345678)
    UPDATE_INTERVAL_SECONDS = 120 # Update interval in seconds (default: 2 minutes)
    ```

5.  **Run the Bot:**
    ```bash
    python main.py
    ```
    For continuous operation, consider using `screen` or `tmux` on Linux, or a process manager like `PM2` or `systemd`.

---

## 🤖 Discord Commands

These commands allow you to manage the NNH VPS Pulse bot directly from your Discord server.

*   **`!status`**
    *   **Description:** Initiates or refreshes the VPS status message in the configured `STATUS_CHANNEL_ID`. If a previous status message exists, it attempts to delete it before sending a new one.
    *   **Permissions:** `Manage Channels`

*   **`!startstatus`**
    *   **Description:** Starts the automatic status updates loop if it's currently stopped.
    *   **Permissions:** `Manage Channels`

*   **`!stopstatus`**
    *   **Description:** Halts the automatic status updates and attempts to delete the existing status message from the channel.
    *   **Permissions:** `Manage Channels`

---

## ⚙️ Configuration

The following variables in `main.py` are essential for customizing your bot:

*   **`TOKEN`**: Your Discord bot's authentication token. **Keep this secret!**
*   **`STATUS_CHANNEL_ID`**: The unique ID of the Discord channel where the bot will post and update the VPS status message.
*   **`UPDATE_INTERVAL_SECONDS`**: The frequency (in seconds) at which the bot will fetch and update the VPS status. Default is `120` (2 minutes).

---

## 🤝 Support

Having trouble setting up or running NNH VPS Pulse?
Join the official **No Name Hosting Discord server** or contact our dedicated support team for assistance!

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---
