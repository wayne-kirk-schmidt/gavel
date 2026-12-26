# GAVEL / demo

[Repository](../README.md)

[Containerfile](Containerfile) packages the [health server](server.py).



```sh
podman build -t chassis-demo:0.1.0 -f demo/Containerfile demo
podman run --rm -p 127.0.0.1:8080:8080 -e CHASSIS_MODULE=gavel -e CHASSIS_ROLE=gavel-review chassis-demo:0.1.0
```

In a second terminal run `curl -fsS http://127.0.0.1:8080/readyz`. Expect the selected role and demo status. Stop the container with Ctrl+C.


