# Game development

## Game feel

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Coyote time | A short grace period when the player can still jump after leaving a ledge. | The jump doesn't work near edges | Add 100 milliseconds of coyote time to the jump. Make the length a setting I can tune. |
| Input buffering | Storing a button press made slightly early and using it at the first valid moment. | It ignores my button presses | Add input buffering to the jump: a press up to 120 milliseconds before landing still counts. |
| Variable jump height | A jump whose height depends on how long the button is held. | Every jump feels the same | Add variable jump height: cut the upward speed when I release the button. Keep the maximum height as it is. |
| Hit stop | A pause of a few frames when an attack connects. | The hits feel weak | Add hit stop of four frames to heavy attacks and two to light ones. Keep the timer and menus running. |
| Telegraph | A visible or audible warning before an attack. | The enemy attacks feel unfair | Add a telegraph to each boss attack: a pose and a sound at least half a second before the hit. |

## Levels

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Critical path | The route the player must take to finish the level. | What does the player have to do here? | Map the critical path for this level. Mark everything else as optional and say what the player misses by skipping it. |
| Wayfinding | Cues such as light, color and landmarks that show players where to go. | Players keep getting lost | Improve the wayfinding in this level with light, color and one landmark. Don't add arrows or text. |
| Gating | Blocking progress until the player has a certain item, skill or key. | Stop players from getting there too early | List the gating in this level: each lock, what opens it and where the player finds that. |
| Greybox | A playable level built from plain shapes to test the layout before the art. | Build a quick version of the level | Build a greybox of this level with plain shapes only. List the jump distances and sight lines I should test. |
| Environmental storytelling | Using places and objects to tell the story. | Tell the story without a cutscene | Use environmental storytelling in the abandoned lab: five objects that show what happened, with no text. |

## Balance

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Core loop | The short set of actions the player repeats throughout the game. | It gets boring | Describe the core loop in one sentence. Then list what makes the tenth time through different from the first. |
| Difficulty curve | How the challenge changes as the game goes on. | It's too hard | Chart the difficulty curve by level from deaths and completion times. Flag every sudden jump. |
| Dominant strategy | A choice so strong that there is no reason to pick anything else. | Everyone uses the same weapon | Check these six weapons for a dominant strategy. Show the numbers, then propose one change. |
| Currency sink | Something that takes money out of the game's economy. | Players have too much gold | List every source of gold and every currency sink. Propose two new sinks that players would want to use. |
| Rubber banding | Helping players who are behind, or slowing the leader, to keep a game close. | The race is over in the first minute | Add rubber banding to the computer racers, capped at 5% of their speed. Turn it off in ranked races. |

## Characters and chance

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Finite state machine | A set of states with rules for moving between them, where only one is active at a time. | The character attacks while it's climbing | Model the player as a finite state machine: idle, run, jump, climb, attack. List every allowed transition. |
| Behavior tree | A tree of tasks and conditions that decides what a character does next. | Make the enemies smarter | Write a behavior tree for a guard: patrol, investigate a noise, chase, search, return to patrol. |
| Pathfinding | Finding a route around obstacles. | The enemies walk into walls | Add A* pathfinding on this grid. Let enemies cross water at three times the cost of dry ground. |
| Seeded generation | Random results that repeat exactly when you start from the same number. | I can't get that level back | Use seeded generation for the levels. Show the seed on the pause screen so I can reproduce a bug. |
| Loot table | A list of possible drops and the chance of each. | Decide what the boss drops | Write a loot table for this boss: item, chance and value. Guarantee a rare item by the tenth win. |

## Performance

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Frame budget | The time allowed to produce each frame. | The game stutters | Work to a frame budget of 16.7 milliseconds. Profile this scene and show how much of it each system uses. |
| Delta time | The time since the last frame, used to keep speed the same at any frame rate. | The game runs faster on my new computer | Move the player using delta time. Check that the speed matches at 30, 60 and 144 frames per second. |
| Object pooling | Reusing a fixed set of objects instead of creating and destroying them. | It stutters when I shoot | Use object pooling for the bullets. Start with 200 and log a warning when the pool runs out. |
| Level of detail | Simpler versions of a model for when it is far away. | The big areas run slowly | Give the trees three levels of detail. List the triangle count and the switching distance for each. |
| Client side prediction | Showing a player's move at once, then correcting it when the server answers. | Online play feels laggy | Add client side prediction to player movement. When the server disagrees, correct the position smoothly. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Hit stop | Many hits land at once. The game will seem to stall. |
| Rubber banding | You mean players snapping back to an old position online. That is a network problem with the same name. |
| Behavior tree | The character has only two or three states. Use a finite state machine. |
| Object pooling | The objects are created rarely. The pool adds code and uses memory for no gain. |
| Delta time | The code already runs at a fixed time step. |
