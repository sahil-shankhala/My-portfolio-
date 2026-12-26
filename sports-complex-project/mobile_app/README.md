# Sports Complex Management System - React Native Mobile App

This mobile application is built using **React Native (Expo)** as specified in the BCA Sem-5 Minor Project documentation (GTU Guidelines).

## Features
- **Live Match Scoreboard**: Real-time scorecards, overs/points counter, live status indicator.
- **Coach & Admin Scorepad**: Quick buttons for adding runs (+1, +2, +4, +6) and wickets.
- **Player Details & Records**: Player performance statistics, matches, jersey numbers, fitness index.
- **Ground & Facility Booking**: View sports complex facilities and booking statuses.
- **Dark & Light Mode**: Seamless theme switching with high-contrast accessibility.
- **Role Switcher**: Admin, Organization, Coach, Player modes.

## How to Run the Mobile App

1. Ensure the Django backend is running:
   ```bash
   cd ../backend
   python manage.py runserver
   ```

2. In this `mobile_app` directory:
   ```bash
   npm install
   npx expo start
   ```

3. Scan the QR code using the **Expo Go** app on your Android/iOS phone, or press **`w`** in the terminal to view in a web browser.

