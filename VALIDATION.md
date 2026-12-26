# Validation checklist

- [ ] Run the README commands from a clean extraction. Confirm nine tests pass.
- [ ] Compare v1.0 and v1.1. The new amendment changes the response and leaves the receipt untouched.
- [ ] Check the source index and review attribution in the v1.2 snapshot.
- [ ] Test unsigned, missing, late and wrong-order amendments. No simulation ZIP should appear for any of them.
- [ ] Clear review.approve and confirm the final draft is withheld.
- [ ] Repeat the same case into a fresh folder. Compare the JSON hashes.
- [ ] Run the [README](README.md) CHASSIS commands. Verify dependency hashes, matching 0.2.0 module and chart, and CHASSIS 0.2.1 pin.
- [ ] Confirm default rendering is empty, enabling alone fails, and explicit demo mode creates one pilot-gavel-review Deployment in pilot.
- [ ] Run the [optional Podman check](demo/README.md). Check /healthz and /readyz for demo true, module gavel and role gavel-review.
- [ ] Preview the logo and folder links. Confirm work outputs, sensitive records and secrets are absent from Git.
- [ ] Review licensing and CI results before tagging. Record any checks skipped locally.
