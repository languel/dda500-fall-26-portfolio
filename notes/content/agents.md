# Agents

The studio uses a coding agent to make a small project and deploy it. The class board collects starting points for games, writing, drawing, and 3D experiences, alongside browser technologies and Git terms.

## Work in observable steps

A coding agent can inspect files, edit them, and run tools. Define the boundaries in which it can work and how you will check the output. Begin with a single interaction that should work on an ordinary browser visit. Give the agent the starting file, the inputs, and what successful behavior looks like. Ask for a small change, review the diff, open the page, and try the interaction yourself.

A Git **repository** records the project history. A **branch** names a line of work. A **worktree** gives a branch a separate checkout. A **deploy** publishes a build to its destination. A successful commit or push says little about whether the deployed URL works. Test both the source checkout and the published page.

## Pick the smallest medium that serves the idea

p5.js works well for sketches with an explicit drawing loop. Three.js gives you a scene, camera, lights, and assets for spatial work. A physics engine can help when contact and movement are central to a design. WebGPU and browser inference runtimes are worth investigating if the project needs GPU compute or an embedded model. Try the work on a second machine before treating those features as baseline requirements.

The board juxtaposes made-with-code artworks, text-driven narrative sites, animated mascots, 3D starter projects, and simulated characters. Read each as an example of a relationship between code and experience. Ask what you could rebuild in a day, and where the complexity actually lives.

## Studio deliverable

The board asks for links to the GitHub project and the deployed result. Make the experience discoverable with a clear starting state, controls that can be learned quickly, and attribution for borrowed assets. Document one consequential author decision, one change the agent made, and one thing you tested yourself. Save a local copy that can be reopened with short setup instructions.

## Reading and references

- [In-class homework demo](https://languel.github.io/homework/)
- [Instructor portfolio example](https://github.com/languel/portfolio-example)
- [Software Structures — Whitney Artport](https://artport.whitney.org/commissions/software-structures-2016/map.html)
- [The Waste Land](https://the-waste-land.netlify.app/)
- [Invisible Cities interactive reference](https://invisible-cities.vercel.app/)
- [Generative Agents](https://arxiv.org/abs/2304.03442)
- [AI Town](https://github.com/a16z-infra/ai-town)
- [threejseval](https://threejseval.com/)
