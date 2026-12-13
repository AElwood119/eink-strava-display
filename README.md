# E-Ink Strava Display

A Python-based E-Ink dashboard that displays personalised Strava training statistics and visualisations using a Raspberry Pi and Pimoroni Inky Impression.

## Project Objectives

- Retrieve activity data automatically using the Strava API.
- Calculate and visualise running and training statistics.
- Display information on a standalone E-Ink dashboard.
- Operate autonomously with minimal user interaction.
- Develop a reliable, maintainable and modular Python application.

## Planned Features

- Weekly, monthly and annual running mileage.
- Historical training volume graphs.
- Elevation gain and training duration.
- Recent activity summaries.
- Personal bests.
- Automatic authentication token renewal.
- Periodic data and display updates.
- Offline operation using cached activity data.

## Hardware

- Raspberry Pi 4.
- Pimoroni Inky Impression 7.3-inch colour E-Ink display.
- Future potential migration to a Raspberry Pi Zero 2 W.

## Software

- Python
- Pillow
- Requests
- Flask
- Python-dotenv
- Strava API
- Pimoroni Inky Python library

## Development Roadmap

- [ ] M1 – Hardware Acquisition and Commissioning
- [x] M2 – Project Setup and Hello World
- [ ] M3 – Strava API Integration
- [ ] M4 – Display Real Training Data
- [ ] M5 – Polish and Automate

The project is currently in active development, focusing on reliable Strava authentication and automatic token renewal.

## Documentation

- `notes/` – Technical research, learning notes and design decisions.
- `logs/` – Development progress and next steps.
- GitHub Issues – Outstanding development tasks.
- GitHub Milestones – Project objectives and completion criteria.

## Security

API credentials, authentication tokens and personal activity data are stored locally and excluded from version control.

## References

- [Strava API Documentation](https://developers.strava.com/docs/)
- [Strava API Getting Started](https://developers.strava.com/docs/getting-started/)
- [Strava Authentication](https://developers.strava.com/docs/authentication/)
- [Pimoroni Inky Python Library](https://github.com/pimoroni/inky)