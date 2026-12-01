# Windows P2P Webcam Streaming and Digital Night Vision

Feature proposal for StarDesk. This is an independent alpha-stage Deskonect research project, not an official StarDesk product or a claim of bounty acceptance.

The original private project implements Windows webcam capture with Python/OpenCV and aiortc WebRTC, ICE/STUN-first media transport, optional TURN, authenticated short-lived signaling, an authorized background agent, on-demand capture, adaptive output size, and five digital low-light modes (off, auto, full color, monochrome and green). It includes conservative camera exposure assistance and local image diagnostics. The default low-light engine uses luminance/chrominance separation, spatial denoising, motion-gated temporal smoothing, contrast enhancement and highlight protection. Optional experimental processing paths are not validated production features.

## Potential benefits

Ordinary webcams can benefit from software enhancement without a mandatory paid AI API or IR hardware. Direct media transport avoids relaying video through the signaling service when ICE selects a direct path. On-demand capture may reduce idle load. The components can be evaluated independently of the original UI and authentication backend.

## Honest limitations

The developer has observed slow connection establishment; no standardized timing benchmark is available. Signaling, ICE gathering and camera initialization are candidate bottlenecks, not proven causes. NAT/CGNAT/firewalls can prevent direct connections; TURN requires reachable relay infrastructure. Reconnection, long-session stability, CPU/FPS, high-resolution streaming, multi-view performance and driver compatibility need more hardware tests. Low-light enhancement may introduce noise, softness, color shifts and highlight clipping. No software can recover scene detail when the sensor captures no usable light. Background reception requires an authorized Windows user session; account compromise remains a security concern. There has not been an independent security audit.

Historical project records report one Android 16 / 4G+ to Windows webcam cross-network success. That is not evidence of a Windows-to-Windows acceptance test. The private main branch is 0.3.4-alpha, described as not yet built/released in its README; the latest recorded released build is 0.3.3-alpha.98. This repository does not include the full implementation, actual hardware footage or a measured networking benchmark.

The included offline Python example illustrates simplified image enhancement on a synthetic scene. The output is not real webcam footage and is not output from the full private algorithm. See the main README for reproduction steps.

If the StarDesk team is interested, please reply to the original proposal email. The developer is willing to share the relevant full Windows P2P webcam and night-vision source and technical documentation at no charge, via a separate private GitHub invitation for designated engineers. Commercial integration and redistribution terms can be confirmed separately. No Android implementation, unrelated remote-desktop modules, private configuration, keys or credentials are included.
