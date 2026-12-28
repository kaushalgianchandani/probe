# GCM optimization catalogue

Use this index to find tested changes that address the same measured cost. The [checklist](../optimization-checklist.md) suggests experiments. The catalogue records how particular experiments turned out.

No entries have been cleared for sharing yet.

## Find a match

1. Identify the kernel, the limiting operation and the required data dependencies.
2. Compare the grid, staggering, memory layout, decomposition and communication pattern. A different model can share the same bottleneck. The same model can use a different solver or MPI path.
3. Open only likely matches. Check the implementation and the conditions that would rule out reuse. Treat the reported speedup as evidence for the original workload only.
4. Test the idea against the current model's control. Revisit a rejected strategy only if the relevant conditions changed.

## Contribute a result

Use `$probe contribute` to check for related discussions and draft a reply or new topic. For manual submissions, fill in the [entry template](../../templates/optimization-entry.md) yourself. Leave the ID blank. Review the draft for sensitive information and share cleared results in [GitHub Discussions](https://github.com/kaushalgianchandani/probe/discussions). Add new evidence to an existing discussion when possible. Maintainers review submissions and curate this index.

## Maintainer notes

Assign a stable ID and link its title here with the kernel, technique, infrastructure requirements and outcome. Use one entry per independently testable change or completed campaign. For a combined benchmark, explicitly identify which effects were isolated.

Include negative results when they explain a limitation. Distinguish an inconclusive measurement from a slowdown. Cite the evidence and record unknowns. Only add material cleared for distribution. Keep unpublished catalogues outside the shared repository and omit private links and identifiers.

For campaign summaries, require a direct comparison of the original and final implementations with matched inputs, hardware and timing windows. Check numerical evidence and timing variability. Report the measured scope and link related experiments. Count the campaign once, even if a contributor repeats a measurement or adds another timing scope.
