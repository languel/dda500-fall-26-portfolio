# Diffusion

This session introduces streaming diffusion on a Mac and points to ComfyUI, TouchDesigner, and p5.js as places to build a live image workflow.

## From one image to a stream

Diffusion-based image generation starts with noise or an image representation and iteratively constructs or modifies a visual result. Text or visual conditions guide the process. A live workflow repeats it while an input changes. The practical questions become how often the system can generate an output, how quickly the output responds to the input, and how much detail or consistency it preserves between frames.

A low-latency image generator may still sit inside a slow pipeline. Separate source capture, input conversion, model inference, and display when measuring it. Compare perceived responsiveness while moving or drawing, then check image quality in a still. Lower input resolution, sampling effort, or update rate in separate tests so you can see what each change costs.

## Divide the work across tools

Use a browser sketch or a TouchDesigner network to capture and shape an input. Use a visual model graph when it helps you inspect conditions and reproduce the image settings. Genereti contributes live visual, sound, and code nodes in a ComfyUI workflow. The board also points to tools for running language models locally. Those tools address a different stage if you add a text assistant or generate prompts programmatically.

A live study can be deliberately small. Try one input, one visual transformation, and one display. Map a control that a viewer can discover. Save one known-good graph or sketch and its dependencies before you tune the system.

## Studio exercise

Make a source that is easy to repeat, such as a moving outline or a looped webcam clip. Capture the source and output together. Test one setting for responsiveness and a different setting for resemblance to the source. Describe the trade-off and show which setting you would keep for a live presentation.

## Reading and references

- [Genereti](https://github.com/languel/genereti)
- [Comfy](https://comfy.org/)
- [MLXServe](https://mlxserve.com/)
- [Unsloth](https://unsloth.ai/)
- [Qwen Image local workflow — Unsloth](https://unsloth.ai/docs/models/qwen-image-2.1)
