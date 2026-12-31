import argparse
import base64
import subprocess
from pathlib import Path

import yaml
from cryptography import x509


CONTEXT = "kind-cloudops-dev"
ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    manifest = ROOT / "kubernetes/cluster/metrics-server.yaml"
    resources = list(yaml.safe_load_all(
        manifest.read_text(encoding="utf-8-sig")
    ))

    if len(resources) != 9:
        raise RuntimeError("Unexpected Metrics Server resource inventory")

    apiservice = next(
        item for item in resources
        if item["kind"] == "APIService"
    )

    if apiservice["spec"].get("insecureSkipTLSVerify") is not False:
        raise RuntimeError("Aggregated API TLS verification is not enforced")

    # I retrieve only the public CA required by the aggregated Metrics API.
    ca_bundle = subprocess.check_output(
        [
            "kubectl", "--context", CONTEXT, "-n", "kube-system",
            "get", "secret", "metrics-server-tls",
            "-o", r"jsonpath={.data.ca\.crt}"
        ],
        text=True
    ).strip()

    certificate = x509.load_pem_x509_certificate(
        base64.b64decode(ca_bundle, validate=True)
    )

    if not certificate.extensions.get_extension_for_class(
        x509.BasicConstraints
    ).value.ca:
        raise RuntimeError("Invalid Metrics Server CA certificate")

    apiservice["spec"]["caBundle"] = ca_bundle

    rendered = yaml.safe_dump_all(resources, sort_keys=False)

    command = [
        "kubectl", "--context", CONTEXT,
        "create", "-f", "-"
    ]

    print("\n=== SERVER-SIDE CONFIGURATION VALIDATION ===")

    subprocess.run(
        command + ["--dry-run=server"],
        input=rendered,
        text=True,
        check=True
    )

    if not args.apply:
        print("PREVIEW ONLY: No Kubernetes resources created")
        return

    # I deploy the validated resources without overwriting existing objects.
    print("\n=== METRICS SERVER DEPLOYMENT ===")

    subprocess.run(
        command,
        input=rendered,
        text=True,
        check=True
    )

    print("\n=== DEPLOYMENT SUMMARY ===")
    print("Metrics Server resources: CREATED")
    print("Public CA bundle: CONFIGURED")
    print("Aggregated API TLS verification: ENFORCED")
    print("Metrics API availability: AWAITING VALIDATION")
    print("METRICS SERVER DEPLOYMENT: SUBMITTED")


if __name__ == "__main__":
    main()
