# UnlimitedBD Caption Studio

Created and owned by Shoukhin.

Convert timed transcript segments to SRT and WebVTT with bounded line wrapping and explicit overlap validation.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Ordered integer millisecond start and end times and transcript text.

Output: SRT and WebVTT strings and cue count.

Limitations: Does not recognize speech or translate text. Timing supplied externally. No external services.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Captions #Subtitles #Srt #Webvtt #Video #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
