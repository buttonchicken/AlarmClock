========================================================================================
                                 THE STARTUP PHASE
========================================================================================

    [ User Input ]  ──( Types "07:30" )──> [ set_alarm() ]
                                                 │
                                         (Calculates Delta)
                                                 ▼
                                      [ Target: 8 Hours Safely ]
                                                 │
                                                 ▼
                                       (Triggers Lock Process)
                                                 │
                                                 ▼
                                        [ prevent_sleep() ]
                                                 │
                     ┌───────────────────────────┴───────────────────────────┐
                     ▼                                                       ▼
            🍏 If macOS (Darwin)                                    🪟 If Windows (NT)
     Spawns background terminal process                        Calls Kernel32 system DLL
       ⚡ `caffeinate -t 28805`                                ⚡ `SetThreadExecutionState`
                     │                                                       │
                     └───────────────────────────┬───────────────────────────┘
                                                 │
                                       (Returns Sleep Handle)
                                                 ▼
========================================================================================
                                  THE WAITING PHASE
========================================================================================

                                        [ time.sleep() ]
                                                 │
                    ┌────────────────────────────┴────────────────────────────┐
                    │  The "Insomnia Guard" process stays active in memory,  │
                    │  blocking the computer from dimming or going to sleep.  │
                    │                                                         │
                    │     🕒 8 Hours Pass (Program consumes 0% CPU power)     │
                    └────────────────────────────┬────────────────────────────┘
                                                 │
                                      (Countdown Reaches Zero)
                                                 ▼
========================================================================================
                                  THE ACTIVATION PHASE
========================================================================================

                                       [ trigger_alarm() ]
                                                 │
                     ┌───────────────────────────┼───────────────────────────┐
                     ▼                           ▼                           ▼
            🪟 Windows OS               🍏 Mac OS (Darwin)             🐧 Linux OS
         Runs `winsound.Beep`       Plays `Ping.aiff` file         Tries `paplay` sound
         At 1000Hz frequency        Speaks text: "Wake up!"        Falls back to Terminal Bell
                     │                           │                           │
                     └───────────────────────────┼───────────────────────────┘
                                                 │
                                                 ▼
========================================================================================
                                  THE CLEANUP PHASE
========================================================================================

                                        [ allow_sleep() ]
                                                 │
                    ┌────────────────────────────┴────────────────────────────┐
                    │  Runs inside a `finally:` block. Whether the alarm goes │
                    │  off normally OR you force-quit it early with Ctrl+C:    │
                    │                                                         │
                    │  • Kills the background `caffeinate` process (Mac)       │
                    │  • Resets the execution state flags to normal (Windows) │
                    └────────────────────────────┬────────────────────────────┘
                                                 │
                                                 ▼
                                     [ Computer Power Balance ]
                                 (Can now sleep naturally again)
