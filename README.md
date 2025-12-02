# ChronoQuest – Interactive Time‑Travel Adventure

ChronoQuest is a story‑driven, text‑based adventure game where you take on the role of **Dr. Aiden Carter**, a quantum physicist who unlocks the secret of traveling between alternate timelines. When strange messages from another version of yourself warn you of an impending catastrophe, you must decide whether to investigate, experiment or ignore the warnings. Every decision you make alters the course of your journey, unlocking multiple endings.

## Game Concept and Story

**Plot Summary:**

Dr. Aiden Carter has spent years researching quantum entanglement and the possibility of traversing parallel universes. Late one night, Aiden discovers a handwritten note on his desk warning him of a catastrophic event that will destroy his timeline. The note is signed by **Aiden Carter**—but the handwriting isn’t his own. He quickly realizes that the message comes from an alternate version of himself who has already faced, and possibly caused, a timeline‑shattering event. Determined to prevent disaster, Aiden must choose between trusting the mysterious note, continuing his research as if nothing has changed, or ignoring the warning altogether. His choices will take him on a journey through various timelines and realities, meeting different versions of people he knows, and confronting the consequences of manipulating time.

**Key Themes:**

- **Cause and effect:** Every decision has far‑reaching consequences, affecting not only Aiden but the fate of entire universes.
- **Self‑discovery:** Players encounter alternate versions of themselves and their colleagues, each reflecting different choices and values.
- **Sacrifice vs. knowledge:** Aiden must balance scientific curiosity with the ethical implications of altering the timeline.

The story has multiple paths and endings, encouraging replay to explore different outcomes. Some paths lead to alternate realities where Aiden becomes a hero, while others reveal darker truths about the cost of playing with time.

## How to Play

ChronoQuest is written in Python and runs in the terminal. You make choices by entering the number corresponding to the option you want.

### Requirements

* Python 3.7 or later.

### Running the Game

1. Clone this repository or download the source code.
2. Navigate to the `chronoquest` directory.
3. Run the game using the command:
   ```sh
   python3 game.py
   ```
4. Read the story and type the number of your chosen option when prompted. Your decisions will lead to different branches and endings.

## Future Enhancements

This project is a proof of concept for an interactive fiction that could later be expanded into a full game suitable for publishing on Steam. Possible improvements include:

- **Graphical interface:** Implementing a graphical front end using a cross‑platform engine (e.g., Godot or Unity) to allow richer visuals and audio.
- **Sound design:** Adding music and sound effects to enhance immersion.
- **Save system:** Allowing players to save and resume progress.
- **Achievement tracking:** Integrating with the Steamworks API for achievements and cloud saves.

## Bonus: Terminal Shooter Prototype

Alongside the interactive fiction, this repository includes a minimalist shooter game (`shooter.py`) built with Python’s built‑in `curses` module. It demonstrates how a real‑time game can work within a terminal. You control a ship at the bottom of the screen, move it left and right using the arrow keys (`←`/`→`) or `a` and `d`, and fire bullets with the space bar. Enemies descend from the top of the screen; if they hit you or reach the bottom, the game ends.

### Running the Shooter

Run the shooter with:

```bash
python3 shooter.py
```

Once started, use the controls listed above. Press `q` at any time to quit. The shooter is intended as a small demonstration and not a full‑featured FPS like Call of Duty, but it shows how more dynamic gameplay could be added within the constraints of this environment.

## License

This project is licensed under the MIT License. See [`LICENSE`](LICENSE) for details.