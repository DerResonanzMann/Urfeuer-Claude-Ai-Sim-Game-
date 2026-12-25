# Emberfolk

**From the first campfire to a city with traffic lights.** A 3D life simulation that runs in your browser, on PC and phone. No install, no account.

**[▶ Play now](https://derresonanzmann.github.io/urfeuer-claude-ai-sim-game-/)**

![The same kind of place in four ages: camp, village, market town, city](docs/00-four-ages.jpg)

You start with a handful of people around a fire. Nobody waits for your orders. They look for food, make their first stone axe, fell trees, build huts, fall in love, argue, get sick, celebrate and grow old. Over the generations the camp becomes a village, a town and finally a modern city. Watch them, help them, be their god, or step in as one of them.

---

## What makes it alive

### People with their own lives
- Every villager has a name, age, family, character, talents, a job and a daily rhythm.
- 35 professions, from gatherer and hunter to glassblower, doctor, police officer and firefighter.
- They remember what happened to them and who helped them. They make friends, marry, have children and choose a leader.
- They get hungry, thirsty, tired, cold, ill and injured. A sprained ankle means limping, a cold means coughing. Others collect herbs and bandage them, and later there is a hospital.

### Nothing appears out of thin air
- Before there is a workshop, people look for a stick and a flint, knap an axe by hand and only then cut down a tree.
- Wood becomes beams and boards, clay becomes bricks, ore becomes iron. Carts and later trucks carry it to the building site.
- Houses, roads and bridges are built piece by piece in front of you.
- A working economy with prices, wages, taxes, shops, trade between towns and trains.

### Six ages
Campfire, Wood, Craft, Market, Steam and Modern. Each has its own houses, clothes, tools, vehicles and jobs, with more than 70 kinds of buildings and objects.

| | |
|---|---|
| ![Campfire age](docs/01-campfire-age.jpg) | ![Village](docs/02-medieval-village.jpg) |
| ![Market town](docs/03-market-town.jpg) | ![Modern city](docs/04-modern-city.jpg) |

### Seasons that matter
- One game day is one month. Trees sprout, bloom, turn colourful and stand bare in winter.
- Snow piles up on ground and roofs. People shovel their own path, a road crew clears the streets, and lumpy snow banks line the edges.
- Paths can freeze. People slip, so they spread ash, sand or salt.
- Feet, cart wheels and tyres leave tracks that slowly fill with new snow. Children roll the balls for a snowman one by one.
- Festivals through the year: spring, midsummer, harvest, Christmas and New Year's Eve.

![A cleared path in winter](docs/07-winter-path.jpg)
![Children rolling a snowman](docs/08-rolling-snowman.jpg)

### Houses that age
Plaster peels, roofs gather moss and ivy climbs the walls of empty houses, leaf by leaf. When a family moves in, they clean up, plant a garden and put up a fence.

![An overgrown house](docs/10-ivy-and-ageing.jpg)

### Good times and bad
Wars between towns, storms, fires, wolves, epidemics, poverty, strikes and many small random events. You can turn most of it up, down or off.

---

## How to play

- **Watch:** follow anyone, read their thoughts and history, speed time up to 100x.
- **Play god:** change the weather, start or stop trouble, place any building of any age, let it be built or finish it at once.
- **Walk among them:** take over a person. Talk, trade, craft, build, fight, ride, drive, swim, take on jobs and rise in rank.
- **Set a goal:** play freely or choose a challenge, and pick the age you start in.

| | Phone | PC |
|---|---|---|
| Move | One finger | WASD or drag |
| Zoom and turn | Two fingers | Mouse wheel, hold right button |
| Menus | Tap the bar | Keys 1 to 9 |
| Walk as a person | Left: walk, right: look | WASD, Shift runs, E acts, F fights |

**iPhone without the browser bar:** open the page in Safari, tap *Share*, then *Add to Home Screen*.

The game itself is currently in German.

![Swimming in a lake](docs/11-swimming.jpg)

---

## How the simulation works

1. **Needs come first.** Every person keeps track of hunger, thirst, sleep, warmth, health, mood and fun. Whatever is most urgent decides what they do next.
2. **Then work.** The town works out what is missing, such as food, planks or bricks, and jobs with a shortage become more attractive.
3. **Tasks are chains.** "Build a house" means find a spot, collect materials, carry them there and assemble them. If a step fails, the person thinks again.
4. **The town plans.** Its leader chooses the next building, road or bridge from what people need. New ages need enough people, buildings and knowledge.
5. **The world reacts.** Feet wear paths into the grass, warmth melts snow, rain makes puddles, felled trees are replanted.
6. **Close is precise, far is cheap.** People and collisions near the camera are simulated in detail. Distant places run in larger steps, so the world can stay big.

Saved games stay in your own browser. You can export them as a file.

## Graphics options

Five quality levels plus a power-saving mode, and separate controls for resolution, shadows, grass, snow depth, fog, blur, ivy and ageing.

## Tech

Plain JavaScript modules with [Three.js](https://threejs.org), no build step. Models, textures and code were generated with scripts. Made by DerResonanzMann together with Claude.
