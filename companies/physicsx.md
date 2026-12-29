# PhysicsX | Who owns the last engineering decision?

**Use as a scaling reference.** For a new early-stage investment I would look for a tool that owns a specific acceptance decision, then ask how much of that tool could be absorbed by a solver partner.

## What the partnership establishes

[Siemens describes LGM-Aero](https://news.siemens.com/en-us/siemens-physicsx/) as trained on a corpus of more than 25 million geometries, together with tens of thousands of fluid and structural simulations. Geometry count and high-fidelity solve count are different denominators. The scarce resource is knowing which solutions make a model reliable on the next family of shapes.

[PhysicsX’s busbar collaboration](https://www.physicsx.ai/resources/physicsx-and-siemens-collaborate-to-advance-data-center-power-infrastructure-with-physics-ai-powered-by-nvidia) extends the approach to thermal behavior in data-center power infrastructure. It uses data generated through Siemens engineering tools. This is evidence of a second engineering domain. It leaves open the cost of adapting the model and whether a new dataset and specialist project were needed.

In [June 2026](https://www.physicsx.ai/resources/physicsx-announces-300m-series-c-to-accelerate-physics-ai-for-industrial-engineering) PhysicsX announced $300m in Series C financing at approximately $2.4bn. It also reported doubled recognized revenue and tripled bookings year over year. The announcement omits the absolute revenue base and terms needed to infer a multiple or recurring margin. I would treat it as evidence of financing capacity and management-reported growth.

## Speed is only one input

Imagine a baseline of 100 solver runs per program. A learned model leaves 20 candidates to verify, but training and maintenance require another 240 solver-equivalent runs per design family. At 80 avoided solves per program, the initial cost is recovered at three programs. Refreshing the model every two programs destroys that advantage. This illustration omits time-to-decision value and false exclusions.

The right experiment with a buyer is to hold out an entire geometry family. Freeze a design objective and constraints, then compare finalists with the customer’s full solver. Count violations, missed feasible designs, engineer hours, extra verification and how often the model declines to predict. Compare against a simple response surface as well as the incumbent process.

## The unresolved ownership question

Ask who owns the solver outputs, the resulting model and the ability to retrain for another customer. Siemens can distribute the workflow and also supply an alternative. [Neural Concept](https://www.neuralconcept.com/) is another reference for how AI enters an engineering review.

**Move up the list** if customers expand to a second problem with falling specialist labor and independently verified results. **Stay cautious** if each domain change resets the economics or the solver vendor controls every route to the customer.

---

[Compare the five cases](README.md) · [Market map](../market/README.md) · [Evidence and limits](../README.md#evidence-and-limits)
