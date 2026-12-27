# The three tools

What each tool needs and what it gives back, so we can design one website that works for all of them.

This comes from reading the code on December 27, 2026. If a tool has changed since then, check its repo and update this page.

| Tool | Version read |
| --- | --- |
| [TomatoSeedCV](https://github.com/Sapkota-Lab/TomatoSeedCV) | `260d7c2` |
| [NeoPest](https://github.com/Sapkota-Lab/neopest) | `bd97bb0` |
| [ActinTrackCV](https://github.com/Sapkota-Lab/ActinTrackCV) | `24c7630` |

## Side by side

| | TomatoSeedCV | NeoPest | ActinTrackCV |
| --- | --- | --- | --- |
| Input | Photo of seeds, whole or cut in half | Photo of one strawberry leaf on a white pad | Microscope video or still image |
| File types | JPG, PNG | JPG, PNG, TIF, and HEIC on some computers | AVI, MP4, JPG, PNG, TIF |
| Scale | mm per pixel | Two points 1 inch apart on a ruler | µm per pixel, plus seconds between frames for video |
| Marking on the image | None | The two ruler points | A cutoff line, and the nucleus for some results |
| Method | Roboflow model (online), or simple thresholding | Color rules | Point tracking and optical flow |
| Current app | Website (Shiny) | Desktop | Desktop |

The main calculation in all three can run without opening a desktop window.

## TomatoSeedCV

**Results**
- Whole seeds: area, perimeter, length, width and shape for each seed
- Cut seeds: rim area and rim thickness

**Good to know**
- Cut seeds only work with a Roboflow API key. Whole seeds use Roboflow if there is a key and simple thresholding if there isn't, so the same photo can give different results.
- Three different scales are built in: 0.005341, 0.0042 and 0.00811 mm per pixel. The app always uses 0.00811 for cut seeds, even if the user enters something else.
- The README describes automatic ruler detection, but the code doesn't use it.

**Where to start in the code:** `segment_seeds` and `summarize_seeds` in `src/train_model.py`

## NeoPest

**Results:** leaf area, possible disease area, percent of the leaf covered, and the remaining leaf area

**Good to know**
- It finds brown tissue. That is an estimate, not a diagnosis.
- It needs the white pad behind the leaf and stops with an error if it can't find it.
- Users can correct the disease area by hand in the desktop app.
- It can't export results to CSV.
- Its code for opening images needs the desktop toolkit (PySide6), so we would have to open images another way.

**Where to start in the code:** `run_explicit_calculation` in `neopest/calculation.py`

## ActinTrackCV

**Results**

| Result | Video | Still image | Needs the nucleus marked |
| --- | --- | --- | --- |
| General movement (µm/s) | Yes | No | No |
| Optical flow (µm/s) | Yes | No | No |
| Movement toward the nucleus (µm/s) | Yes | No | Yes |
| Actin angle (degrees) | No | Yes | Yes |

**Good to know**
- If no scale is entered, it uses 0.265 µm per pixel and 60 seconds per frame. These are not right for every video.
- A video's playback speed (FPS) is not the time between frames. The user has to enter that.
- It finds the cell outline automatically, and the user can adjust it.

**Where to start in the code:** `run_motion_index_analysis` in `actintrack_app/motion_index.py`, `compute_optical_flow_motion_index` in `optical_flow_motion_index.py`, and `compute_structural_orientation` in `structural_orientation.py`

## What this means for our design

- **Always ask for the scale.** A wrong scale gives results that look fine but aren't, so we shouldn't use the built-in defaults.
- **We need a step for marking the image.** Two of the three tools need it.
- **Results look different for each tool.** TomatoSeedCV measures each seed, NeoPest measures one leaf, and ActinTrackCV measures movement over time.
- **We need hand measurements.** None of the repos include any, so we can't say how accurate the tools are yet.
