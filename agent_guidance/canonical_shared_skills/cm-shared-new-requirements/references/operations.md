# Deployment and recovery

Identify which hosts must be available to serve a request. Keep platform-specific work on a capable host and offload other work only when the benefit justifies the added dependency.

Keep one version-controlled source for each service configuration and record changes there before applying them. Inventory services, ports, owning repositories and the ordered steps needed to rebuild a machine. Give the application's repository a deployment entry point that applies its configuration and checks what the live service actually serves. Put operations that can delete deployed files in one place with an inspectable scope.

Classify state by the cost of recreating it. Allow reproducible state, such as caches and downloadable artefacts, to be discarded on rebuild. Keep a recoverable copy of unique records off the host and identify where secrets can be recovered. Give rotating credentials one owner to refresh and persist them, and scope credentials to the intended client.

For remote verification of local changes, send the working tree inputs the check needs, including uncommitted edits. Preserve the remote exit status and let long jobs complete and retain results across a dropped connection.
