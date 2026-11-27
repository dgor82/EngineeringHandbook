# Journeys and smoke tests

Use a GUI journey for behaviour that requires the interface. Exercise server variations through the API and app networking below the GUI where possible. If a platform component requires a device or simulator, exercise it there against a faithful fake.

Give each journey one recognisable user task. Seed the app and fake service directly, launch once, and assert what the person sees as each action creates the next state. For example, a transfer journey can start with the user logged in and check validation, confirmation and the final receipt along the way. Add assertions to a step that already reaches the state. Keep journeys independent, clean up both sides after failure and confine launch shortcuts and fakes to test or debug builds. Measure setup, waits and launches before splitting a slow journey.

For release smoke testing, exercise the happy path for each core activity, including the changed behaviour, through the release entry point. Match the intended configuration, storage and service behaviour with synthetic inputs at realistic volume and arrival rate. Check what the person received, saved or can do next.
