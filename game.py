#!/usr/bin/env python3
"""
ChronoQuest interactive fiction game.

This is a text‑based choose‑your‑own‑adventure game set in a world of
time travel and parallel universes. You play as Dr. Aiden Carter, a
quantum physicist who receives a mysterious note from an alternate
version of himself warning of an impending catastrophe. Your choices
determine whether you save your reality, doom it, or become lost in
another timeline.  To play, run this script with Python 3 and follow
the on‑screen prompts.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional


@dataclass
class Scene:
    """Represents a scene in the game.

    Attributes
    ----------
    description: str
        Narrative text presented to the player.
    choices: List[Tuple[str, str]]
        A list of (choice_text, next_scene_id) pairs. The choice_text
        describes the option and next_scene_id is the key of the next
        scene in the SCENES dictionary. If next_scene_id is
        "END", the game terminates.
    """

    description: str
    choices: List[Tuple[str, str]]


# Define the game's scenes. Each scene has a description and a list of
# choices. Each choice leads to another scene. The key "END" signifies
# that the game ends after that choice.
SCENES: Dict[str, Scene] = {
    "start": Scene(
        description=(
            "\nYou are Dr. Aiden Carter, a brilliant quantum physicist working late\n"
            "at the Institute for Temporal Research. You pour over equations,\n"
            "trying to reconcile quantum entanglement with macroscopic time travel.\n"
            "As the clock strikes midnight, you notice a sealed envelope on your desk.\n"
            "It bears your own handwriting, but the ink is faded and the paper is brittle.\n"
            "You don’t recall writing this note.\n"
        ),
        choices=[
            ("Open the mysterious note.", "note"),
            ("Ignore the note and continue working.", "ignore"),
            ("Go home for the night.", "leave"),
        ],
    ),
    "note": Scene(
        description=(
            "\nYou break the wax seal and unfold the note.\n"
            "The message reads: 'Aiden — There isn’t much time. The experiment\n"
            "will succeed, but it will fracture reality. Only you can stop it.\n"
            "Trust no one, not even yourself.' It’s signed, strangely, with your\n"
            "own name. A chill runs down your spine.\n"
        ),
        choices=[
            ("Search the lab for anomalies or clues.", "anomaly"),
            ("Begin building a containment device to stabilize temporal rifts.", "build"),
            ("Burn the note — maybe this is a prank.", "burn"),
        ],
    ),
    "anomaly": Scene(
        description=(
            "\nYou scan the lab with the quantum array. The detectors go wild as a\n"
            "weak gravitational fluctuation ripples through the lab. Suddenly, a\n"
            "blue‑white rift opens in front of you, swirling like a whirlpool of\n"
            "stars. The air crackles with static.\n"
        ),
        choices=[
            ("Step into the rift to see where it leads.", "future"),
            ("Shut down all equipment and try to seal the rift.", "seal"),
        ],
    ),
    "build": Scene(
        description=(
            "\nYou decide to build a temporal stabilizer. Using spare superconductors\n"
            "and magnetic coils, you assemble a crude containment device.\n"
            "Time is short; the rift grows stronger.\n"
        ),
        choices=[
            ("Attempt to trap the rift’s energy within your stabilizer.", "trap"),
            ("Abandon the device and enter the rift while you still can.", "future"),
        ],
    ),
    "burn": Scene(
        description=(
            "\nYou toss the note into a beaker of solvent. The ink disperses and the\n"
            "paper dissolves. For a brief moment nothing happens. Then alarms\n"
            "start blaring. Through the observation window you see space warp\n"
            "and twist. Without the warning, you had no chance to prepare for\n"
            "the impending catastrophe.\n"
        ),
        choices=[
            ("Watch helplessly as the world tears itself apart.", "end_bad"),
        ],
    ),
    "ignore": Scene(
        description=(
            "\nYou set the envelope aside and focus on your calculations. Hours pass.\n"
            "At 3 AM, the building shakes violently. Monitors flash red with\n"
            "warnings of energy spikes. A rift opens spontaneously, consuming\n"
            "the lab. You realize too late that the note was genuine.\n"
        ),
        choices=[
            ("There was nothing you could do. The timeline collapses.", "end_bad"),
        ],
    ),
    "leave": Scene(
        description=(
            "\nExhausted, you decide to head home. As you lock the lab door, you can\n"
            "almost hear a faint humming from within, but you ignore it. That\n"
            "night, the city skyline glows briefly as reality fractures. You\n"
            "never find out what happened — because you’re erased along with\n"
            "everyone else.\n"
        ),
        choices=[
            ("Reality unravels while you sleep.", "end_bad"),
        ],
    ),
    "future": Scene(
        description=(
            "\nYou step through the rift and are enveloped by a nauseating feeling of\n"
            "falling. When the world stabilizes, you find yourself in a dimly lit\n"
            "laboratory. Everything is similar yet different — old devices are\n"
            "covered in dust, and the calendar shows a date five years ahead.\n"
            "You hear footsteps. An older version of you enters the room, haggard\n"
            "and wary.\n"
            "\n'You shouldn’t be here yet,' he says. 'I sent the note too early. The\n"
            "fracture is worse than I feared. We must merge our stabilizers to\n"
            "seal the Rift once and for all.'\n"
        ),
        choices=[
            ("Work with your future self to stabilize the rift.", "cooperate"),
            ("Distrust your future self and try to return home alone.", "distrust"),
        ],
    ),
    "seal": Scene(
        description=(
            "\nYou shut down the lab’s power grid and attempt to collapse the rift.\n"
            "However, the energy surges beyond your control. The rift pulses and\n"
            "throws you backwards. Time seems to slow. As you watch helplessly,\n"
            "the rift expands and engulfs the facility.\n"
        ),
        choices=[
            ("You are consumed by the expanding rift.", "end_bad"),
        ],
    ),
    "trap": Scene(
        description=(
            "\nYou power up your makeshift stabilizer and direct its field toward the\n"
            "rip in space-time. For a moment, the rift shrinks and seems to\n"
            "stabilize. But the energy is too much for your device; the coils\n"
            "overheat and explode. You're thrown across the room as the rift\n"
            "grows larger.\n"
        ),
        choices=[
            ("Enter the rift as a last resort.", "future"),
            ("Stay and accept your fate.", "end_bad"),
        ],
    ),
    "cooperate": Scene(
        description=(
            "\nTrusting your older self, you combine your devices and feed their power\n"
            "into the rift. The lab trembles as the energy peaks. You feel\n"
            "time folding around you like a sheet being pulled taut. With a\n"
            "piercing flash, the rift shrinks until it is gone.\n"
            "\nYour future self smiles wearily. 'We did it. But remember: every action\n"
            "echoes across realities. Live wisely.'\n"
        ),
        choices=[
            ("You avert the catastrophe and return to your timeline wiser.", "end_good"),
        ],
    ),
    "distrust": Scene(
        description=(
            "\nYou refuse to trust this grizzled version of yourself and flee toward\n"
            "the rift. As you dive in, you hear him shouting warnings. The\n"
            "journey back is rougher; you emerge in a reality where no one\n"
            "recognizes you. Your lab never existed. You're trapped in a world\n"
            "not your own.\n"
        ),
        choices=[
            ("Wander this strange new world alone.", "end_neutral"),
        ],
    ),
    # Endings
    "end_good": Scene(
        description=(
            "\n**Good Ending – Guardian of Time**\n"
            "\nYou and your alternate self succeed in sealing the temporal rift.\n"
            "Having glimpsed the fragile nature of reality, you dedicate the rest\n"
            "of your career to ensuring that reckless experiments never again\n"
            "threaten the timeline. You become a legendary figure in physics,\n"
            "known not for what you published, but for the calamity you prevented.\n"
            "\nThank you for playing ChronoQuest!\n"
        ),
        choices=[],
    ),
    "end_bad": Scene(
        description=(
            "\n**Bad Ending – Collapse of Reality**\n"
            "\nThe rift spirals out of control, consuming the lab, the city, and\n"
            "ultimately your timeline. You feel yourself stretching across infinite\n"
            "moments before darkness washes over everything.\n"
            "\nReality ceases to exist.\n"
            "\nThank you for playing ChronoQuest. Try again to find a better ending.\n"
        ),
        choices=[],
    ),
    "end_neutral": Scene(
        description=(
            "\n**Neutral Ending – A Stranger in a Strange Land**\n"
            "\nYou escape the impending catastrophe, but you find yourself in an\n"
            "alternate timeline where your work was never pursued. Without a lab\n"
            "or colleagues, you must start from scratch. You live the rest of\n"
            "your life anonymously, always wondering what became of the worlds\n"
            "you left behind.\n"
            "\nThank you for playing ChronoQuest. Replay to discover other endings.\n"
        ),
        choices=[],
    ),
}


def play_scene(scene_id: str) -> Optional[str]:
    """Play a single scene and return the id of the next scene.

    Parameters
    ----------
    scene_id : str
        Key of the scene to play.

    Returns
    -------
    Optional[str]
        The id of the next scene to play, or None if the game should
        terminate.
    """
    scene = SCENES[scene_id]
    print(scene.description)
    # If no choices, this is an ending. Return None to end game.
    if not scene.choices:
        return None
    # Display choices
    for idx, (choice_text, _) in enumerate(scene.choices, start=1):
        print(f"{idx}. {choice_text}")
    # Get user input
    while True:
        try:
            selection = input("\nEnter the number of your choice: ").strip()
            choice_num = int(selection)
            if 1 <= choice_num <= len(scene.choices):
                _, next_scene = scene.choices[choice_num - 1]
                return next_scene
        except ValueError:
            pass
        print("Invalid selection. Please enter a valid choice number.")


def main() -> None:
    """Main loop to run the ChronoQuest game."""
    current_scene = "start"
    while current_scene is not None:
        current_scene = play_scene(current_scene)


if __name__ == "__main__":
    main()