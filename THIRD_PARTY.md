# Assets and licenses

Original application code, exercises and tests use the [MIT license](LICENSE). The following files carry their upstream terms.

| Files in this repository | Origin and permission |
| --- | --- |
| `model/nanodet.onnx`, `model/nanodet.py` | Unmodified NanoDet-Plus m 1.5×, 416-pixel FP32 weights and inference wrapper from OpenCV Zoo. The weight file has been renamed. OpenCV credits Sri Siddarth Chakaravarthy for the Zoo contribution. The model directory licenses all its files under Apache-2.0. [Pinned source and license statement](https://github.com/opencv/opencv_zoo/tree/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/object_detection_nanodet) · [Included license](model/LICENSE) |
| `model/labels.txt` | The 80 COCO category names in the Zoo demo's model-output order, reformatted to one name per line. [Source](https://github.com/opencv/opencv_zoo/blob/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/object_detection_nanodet/demo.py) · [Apache-2.0](model/LICENSE) |
| `samples/coffee.png` | Coffee at Pikolo Espresso Bar, photographed by Rachel Michetti and released under CC0. [Original file](https://github.com/scikit-image/scikit-image/blob/v0.24.0/skimage/data/coffee.png) · [Attribution](https://scikit-image.org/docs/0.24.x/api/skimage.data.html#skimage.data.coffee) |
| `samples/chelsea.png` | Chelsea the cat, photographed by Stefan van der Walt and released under CC0. [Original file](https://github.com/scikit-image/scikit-image/blob/v0.24.0/skimage/data/chelsea.png) · [Attribution](https://scikit-image.org/docs/0.24.x/api/skimage.data.html#skimage.data.chelsea) |

The two sample files are unmodified. The screenshot in `docs/completed-example.png` shows the coffee photo with the app's predictions drawn over it. [CC0 1.0 dedication](https://creativecommons.org/publicdomain/zero/1.0/)

## Model and data

`vision.py` adapts the input photo to the pretrained model and maps its output back onto the preview. The bundled model is 3,800,954 bytes. Its published Git LFS SHA-256 is `4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186`. Loading verifies the digest. For a damaged checkout, restore the tracked file with `git restore model/nanodet.onnx`. No download client or API key is needed at runtime. [Upstream weight record](https://github.com/opencv/opencv_zoo/blob/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/object_detection_nanodet/object_detection_nanodet_2022nov.onnx)

The model predicts the listed COCO categories. Its score indicates the model's confidence in a detection. It can confuse similar objects, miss small or overlapping items, or count one item twice. Upstream evaluates on COCO 2017. This repository redistributes no COCO photos or annotation files. The tiny prediction fixture was written for this exercise. [COCO dataset terms](https://cocodataset.org/#termsofuse) · [NanoDet project](https://github.com/RangiLyu/nanodet)

## Teaching references

The numbered practice tasks draw on the MSU AI Club workshop format. The lab text, tests and product flow were written for this assignment. VisionBox was reviewed for structure and has no license identified in its repository metadata. No files from that template or the following example applications are included. [MSU workshop](https://lowell-monis.github.io/msu-ai-workshops/workshops/workshop1/index.html) · [VisionBox](https://github.com/devMonkRahul/visionbox-workshop-starter-template) · [Streamlit/OpenCV example](https://github.com/robmarkcole/object-detection-app) · [Browser detection tutorial](https://huggingface.co/docs/transformers.js/en/tutorials/vanilla-js)

Python packages are installed by the package manager with their own license files and notices. They are not vendored in the repository.
