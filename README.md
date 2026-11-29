# Automatic Stamping Machine

## Introduction
The Automatic Stamping Machine is a revolutionary solution designed to streamline and automate the stamping and printing process. By eliminating the need for manual effort, this advanced machine offers increased efficiency and productivity for companies like ABC Packaging Company. With the ability to stamp the company's logo, address, product details, and more on various objects such as packets, paper/documents, boxes, or bottles, the Automatic Stamping Machine significantly reduces labour-intensive tasks and minimizes the risk of human error. This cutting-edge technology promises to revolutionize the packaging industry by delivering precise and consistent results, improving throughput, and saving valuable time and resources.


## Project Description
The goal of this project is to develop an Automatic Stamping Machine for ABC Packaging Company. The machine is designed to stamp the company's logo, address, product details, etc., on packeted products, paper/documents, boxes, or bottles.

The Automatic Stamping Machine aims to overcome the challenges associated with the current manual process. By automating stamping/printing tasks, the machine increases efficiency, reduces effort, and improves accuracy.

## Documentation
The full design documentation lives in [`docs/`](docs/README.md). It follows the engineering design process from the need statement, problem definition and concept selection, through CAD, circuits and the bill of materials, to the sprint builds and the final model.

## Repository Layout
```
.
├── docs/                      design documentation (formerly the GitHub wiki)
│   ├── images/                diagrams, CAD renders, sketches, photos
│   ├── media/                 demo videos
│   └── reports/               original project report and presentations (2021)
├── hardware/                  mechanical design (Autodesk Inventor)
│   ├── cad/                   parts (.ipt) and assemblies (.iam)
│   ├── laser-cut/             DXF profiles for the acrylic parts
│   └── drawings/              2D assembly drawing
├── firmware/
│   ├── project_code/
│   │   └── project_code.ino   Arduino Mega 2560 sketch (conveyor + stamping control)
│   └── early-drafts/          earlier conveyor/stamping code drafts
├── CODE_OF_CONDUCT.md
├── LICENSE
└── README.md
```

## Hardware
The Inventor CAD models, laser-cut DXFs and drawings are in [`hardware/`](hardware/README.md).

## Firmware
Open `firmware/project_code/project_code.ino` in the Arduino IDE, select **Arduino Mega 2560**, and upload. Pin usage:

| Pin | Direction | Function |
|-----|-----------|----------|
| 2, 3 | Input | IR sensors (packet detection) |
| 11, 12 | Output | Relay / motor driver: conveyor DC motor (100 rpm) |
| 8, 9 | Output | Relay / motor driver: stamping DC motor (10 rpm) |

## Contributing
Thank you for your interest in contributing to the Automatic Stamping Machine project! We welcome contributions from the community to help enhance and improve this project. To ensure a smooth and collaborative experience, please follow these guidelines:

### Code Contributions
- Fork the repository and create your branch from `main`.
- Make your code changes, ensuring they adhere to the project's coding style and guidelines.
- Write appropriate tests to validate your changes.
- Ensure that all existing tests pass successfully.
- Submit a pull request with a clear description of your changes and their purpose.

### Bug Reports and Feature Requests
If you encounter any bugs or have suggestions for new features, please follow these steps:

- For bug reports, provide detailed steps to reproduce the issue and include any relevant error messages or screenshots.
- For feature requests, clearly describe the desired functionality and explain how it would benefit the project.

### Communication
For general discussions, questions, or feedback related to the project, you can mail me or other team members. Our work emails are provided in our profiles.

### Code of Conduct
This project adheres to the [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code and contribute to creating a positive and inclusive environment for all.
### License
This project is licensed under the MIT License. Please see the [LICENSE](LICENSE) file for more details.
## Acknowledgements
We would like to express our sincere gratitude to Ms Radhika. Amashi for their guidance and support throughout the development of this project. Their expertise and insights have been invaluable in shaping the direction of the Automatic Stamping Machine.

We would also like to thank KLE Technological University for providing us with the opportunity to work on this project as part of our academic curriculum. Their resources and encouragement have been instrumental in the successful completion of this endeavour.
## Team Members
- [Pavan. Patil](https://github.com/pavanmp72826)
- [Ankita. Basutakar](https://github.com/01fe20bar018)
- [Prakash. Bidarkundi](https://github.com/01fe20bme106)
- [Jyoti. Tambake](https://github.com/J01fe20bme100)
