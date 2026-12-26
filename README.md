# GAVEL

<img src="assets/logo.png" alt="GAVEL" width="280">

**GAVEL powered by GBR, built on CHASSIS.**

Goal-based Analysis, Validation, Evidence and Learning • v0.2.0 · CHASSIS 0.2.1

GBR (Goal-Based Reasoning) works backward from the objective to its requirements and forward from evidence to findings.

## Run the local replay

When a new amendment arrives, which parts of the negotiation package need another look? Run a synthetic delivery dispute through three revisions. Python 3.11+ with the standard library is sufficient on macOS or Linux. Run from this directory.

~~~sh
python3 -m unittest discover -v
python3 -m gavel examples/delivery.json work/demo
cat work/demo/v1.2.md
~~~

Use a fresh output path for each run. v1.0 and v1.1 stay on hold. The supplied simulated reviewer confirms scope and delivery at v1.2. The 12 May receipt precedes the revised 15 May deadline by three days. Inspect simulation.zip for all snapshots and briefs. Change the update order to PO-18 in a copy and rerun to see the hold.

**Synthetic records only.** The review flag is editable test input. Files are plaintext. There is no authenticated approval, source verification, client isolation or external transmission. No legal advice or filing.

[Component guide](docs/COMPONENTS.md) · [Validation](VALIDATION.md) · [Module contract](module.yaml)

## Check the CHASSIS module

The gavel-review container serves synthetic health checks only. The case replay runs independently.

Use Python 3.11+ and Helm 3.17.3. From this repository root run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python tools/verify.py
helm template pilot chart -f module.yaml --namespace pilot --set enabled=true,demo=true
```

The verifier checks the [dependency lock](chassis.lock.json), validates the contract and tests disabled, blocked and demo rendering. Expect one Deployment in the pilot namespace. No cluster is needed. The SDK and library chart are bundled. Python dependencies and Helm must be available separately.

## Optional local container exercise

```sh
podman build -t chassis-demo:0.1.0 -f demo/Containerfile demo
podman run --rm -p 127.0.0.1:8080:8080 -e CHASSIS_MODULE=gavel -e CHASSIS_ROLE=gavel-review chassis-demo:0.1.0
```

In a second terminal run `curl -fsS http://127.0.0.1:8080/readyz`. Expect the selected role and demo status. Stop the container with Ctrl+C.

See the [validation checklist](VALIDATION.md). Review licensing before publication. Update bundled dependencies and their hashes together after compatibility testing.

## Repository map

- [assets](assets/README.md)
- [gavel](gavel/README.md)
- [gbr](gbr/README.md)
- [examples](examples/README.md)
- [docs](docs/README.md)
- [tests](tests/README.md)
- [tools](tools/README.md)
- [vendor](vendor/README.md)
- [vendor/sdk](vendor/sdk/README.md)
- [chart](chart/README.md)
- [chart/charts](chart/charts/README.md)
- [chart/charts/chassis-workload](chart/charts/chassis-workload/README.md)
- [chart/charts/chassis-workload/templates](chart/charts/chassis-workload/templates/README.md)
- [chart/templates](chart/templates/README.md)
- [.github](.github/README.md)
- [.github/workflows](.github/workflows/README.md)
- [demo](demo/README.md)

License
=======

Copyright 2026 

* Wayne Kirk Schmidt (wayne.kirk.schmidt@gmail.com)

Licensed under the Apache 2.0 License (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    license-name   Apache 2.0 
    license-url    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

Support
=======

Feel free to e-mail me with issues to: 

+   wayne.kirk.schmidt@gmail.com

I will provide "best effort" fixes and extend the scripts.
