# CyCodeIDE assistant integration

This sidecar is for assistants; it is not human manual content. Follow the project's
AGENTS.md and its execution/Actions restrictions. Use the actual native CyMCPSDK
registry and the connected IDE Engine for live documents; a separate headless
process does not share unsaved buffers. Discover capabilities and argument schemas
rather than assuming compiler availability. Preserve revisions, preview changes,
apply and save explicitly. Never expose private descriptors or credentials.
Documentation verification histories and authoring notes stay in .CyDocBuild/internal/.

Use cy_tools_search(view="categories") before requesting individual schemas. Discover documentation with view="documentation"; read only explicit resources. Use SDK retained-result grep cursors rather than replaying writes. Embedded cy_tools_execute is available when Code Mode is enabled; return minimal useful data and preserve cancellation.
