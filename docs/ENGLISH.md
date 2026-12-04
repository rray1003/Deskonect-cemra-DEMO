# Windows P2P Webcam Streaming and Digital Night Vision (Windows & Android Viewers)

Feature proposal for StarDesk. This is an independent alpha-stage Deskonect research project, not an official StarDesk product or a claim of bounty acceptance.

The original private project implements Windows webcam capture with Python/OpenCV and aiortc WebRTC, ICE/STUN-first media transport, optional TURN, authenticated short-lived signaling, an authorized background agent, on-demand capture, adaptive output size, and five digital low-light modes (off, auto, full color, monochrome and green). It includes conservative camera exposure assistance and local image diagnostics. The default low-light engine uses luminance/chrominance separation, spatial denoising, motion-gated temporal smoothing, contrast enhancement and highlight protection. Optional experimental processing paths are not validated production features.

## Sharing scope

The camera host is always a Windows computer. Both Windows and Android devices may act as viewers of an authorized Windows webcam. The Android viewer receives the Windows video stream and may select the host-side digital night-vision mode through an authorized WebRTC data channel. The existing project documents one successful Android 16 / 4G+ cross-network direct connection to a Windows webcam. iOS is not included. No mobile camera capture or sharing, mobile screen capture or sharing, mobile remote viewing as a host, or mobile remote control is included. The public offline example does not contain a runnable Android client.

## Potential benefits

A user can view an authorized Windows webcam from a Windows computer or an Android phone, without sharing the phone's own camera or screen. Ordinary webcams can benefit from software enhancement without a mandatory paid AI API or IR hardware. Direct media transport avoids relaying video through the signaling service when ICE selects a direct path. On-demand capture may reduce idle load. The components can be evaluated independently of the original UI and authentication backend.

## Honest limitations

The developer has observed slow connection establishment; no standardized timing benchmark is available. Signaling, ICE gathering and camera initialization are candidate bottlenecks, not proven causes. NAT/CGNAT/firewalls can prevent direct connections; TURN requires reachable relay infrastructure. Reconnection, long-session stability, CPU/FPS, high-resolution streaming, multi-view performance and driver compatibility need more hardware tests. Low-light enhancement may introduce noise, softness, color shifts and highlight clipping. No software can recover scene detail when the sensor captures no usable light. Background reception requires an authorized Windows user session; account compromise remains a security concern. There has not been an independent security audit.

Historical project records report one Android 16 / 4G+ to Windows webcam cross-network success. That is not evidence of a Windows-to-Windows acceptance test. As checked on 2026-12-04, the private project's README lists 0.3.4-alpha.100 as the latest released build, with local dual-platform builds and automated checks passed; physical Android/HyperOS, cross-network media and in-place upgrades remain unvalidated for that build. The historical mobile-to-Windows success is not a new Build 100 hardware test. This repository does not include the full implementation, actual hardware footage or a measured networking benchmark.

The included offline Python example illustrates simplified image enhancement on a synthetic scene. The output is not real webcam footage and is not output from the full private algorithm. See the main README for reproduction steps.

If the StarDesk team is interested, please reply to the original proposal email. The developer is willing to share the relevant full Windows webcam host, Windows and Android viewer-only P2P streaming and night-vision source and technical documentation at no charge, via a separate private GitHub invitation for designated engineers. Commercial integration and redistribution terms can be confirmed separately. No full Windows or Android streaming implementation is published in this public repository. Any later private delivery will include only the Windows webcam host and relevant Windows/Android viewing modules, after separating them from all mobile hosting, capture, sharing and remote-control functions. Unrelated remote-desktop modules, private configuration, keys and credentials are excluded.
