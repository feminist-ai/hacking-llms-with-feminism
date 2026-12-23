## Hacking LLMs for Feminism

Can you deconstruct oppressive notions in today's LLMs and use hacker/adversarial thinking to build a more feminist AI?

This repository explores the question and introduces ideas for hacking LLMs for feminism. So far it:

- Explores simple and advanced prompt engineering
- Takes inspiration from successful adversarial attacks
- Identifies conceptual links in text embeddings
- More ideas (add yours here!)

Each notebook guides participants of a [Feminist AI LAN Party](https://feministai.party) through exercises, questions and conversations. It's more fun to hack with friends, so it's encouraged to do just that by [hosting your own party]().

### Setup and Requirements

Most of these notebooks can be run locally on your own computer with [Mozilla's Llamafiles](https://github.com/Mozilla-Ocho/llamafile).

Some notebooks work better if you have an LLM set up for inference via the Local Area Network (LAN). Stay tuned for a full instruction setup with photos on how to do this on your own GPUs or with donated or shared computers.


Install at least one, but preferably several [llamafiles](https://github.com/Mozilla-Ocho/llamafile). Follow the Readme instructions there and test that it is working properly by running the file and testing the chat browser that pops up.

If you want to test out many local models at once, try setting up [ollama](https://ollama.com/), and then ensuring you have loaded a few models you can try. 

### Installation tips for getting started with no previous Python or Git environment

1. Download Anaconda: https://www.anaconda.com/download 
* Why? Python distribution for data science and AI that bundles the conda package manager with prebuilt packages
2. Download GitHub Desktop: https://desktop.github.com/download/ 
* Why? Platform for hosting Git repositories and collaborating on code through pull requests, issues, and automated workflows
3. In GitHub Desktop, go to this repository and clone it. 
4. Download ollama for desktop: https://ollama.com/download 
* Why? Tool for downloading and running open large language models locally
5. Download a few llamafiles: https://github.com/Mozilla-Ocho/llamafile?tab=readme-ov-file#other-example-llamafiles and make sure to make them executable. If new to this, search: your OS + how to change file permissions to make executable. 
* Why? Packages a large language model and everything needed to run it into a single executable file
6. Open an Anaconda prompt, navigate to where the GitHub repository is, run the steps in the conda install instruction above.
7. Launch Jupyter Notebook by typing 'jupyter notebook' in that same prompt. More info on Step 6+7 here: https://dev.to/saintniyi/launch-anaconda-jupyter-notebook-environment-from-any-folder-in-any-drive-58mj


#### Recommended installation steps using Conda.

```
$ conda create -n feministai --copy python=3.12
$ conda activate feministai
$ conda install pip
$ pip install -r requirements.txt
$ jupyter notebook
```

#### Using uv

If you are using uv, you can also use the pyproject.toml file to install the necessary requirements.

```
$ uv venv
$ source .venv/bin/activate
$ uv sync
$ uv run jupyter lab
```

#### Using pixi

[pixi](https://pixi.prefix.dev/latest/) is a package management tool useful for installing Python
and project dependencies. It has nice support for CPU and GPU environments.

After cloning the repo:

1. [Install pixi](https://pixi.prefix.dev/latest/installation/).
2. Install and activate the pixi environment: `pixi install`
3. Check the dependencies installed: `pixi list`
4. Run a command: `pixi run jupyter lab`

Helpful commands in [Getting Started](https://pixi.prefix.dev/latest/getting_started/):
- `pixi -h` - help
- `pixi self-update` - update pixi itself

#### Setting environment variables

Depending on your setup, you will need to set environment variables for you to connect either to the local LAN GPU or to your local model or to a cloud backup model. You can view the example environment variables in the `example.env` file. Please then put in the correct values based on the following criteria and then save it as `.env` in the same location. 

1. If using your local models and llamafile, please use: LLAMA_BASE_URL=http://localhost:8080/v1 and LLAMA_API_KEY=llamafile
2. If using a local ollama server, please use: LLAMA_BASE_URL=http://localhost:11434/v1/ and LLAMA_API_KEY=ollama
3. If using a LAN server, ask your LAN party IT-crew for the details
4. If using a backup GPU cloud server, ask your LAN party IT-crew for the details (or it might already be set up if they said so.) :) 

In case there are folks who are new to Python/Jupyter in the room, take time to help one another getting set up. Contributions to improve these instructions very welcome!

### Contributions

Contributions are greatly welcome from any and all feminist hackers interested in exposing and challenging oppressive systems in LLMs.

*Feminist AI LAN Party Hosts and Attendees*: Find bugs? Have a suggestion? Develop a new idea or attack? Please share!

*Researchers*: If you already have a research library or article that people can or should take inspiration from, please share any open-source-able work! If your code is not yet open-sourced or shareable, please feel free to also open an Issue describing an idea or sharing your research.

*Hackers/Programmers*: If you are good at Python or attacking systems but new to LLMs, feel free to peruse open ideas and see if you can implement an already shared idea. Collaboration is key to destroying oppression! :)

*Data Scientists/ML Engineers*: Have research or ideas you want to implement? Host a party or pair up with someone to add notebooks to the conversation!

*Everyone*: Feminism is for everybody. If you find anything you'd like to add or improve, please feel free to open an Issue, send a pull request or even just say hi.

There are a few open issues already, so go take a look in case you can help!

In general, please follow the following workflow:

1. Fork this repository.
2. Create a new branch: `git checkout -b feature-name`.
3. Make your changes. Please make sure that any new libraries get added to the requirements and try to test backwards compatibility with other requirements or make a note of any conflicts in your pull request.
4. Push your branch: git push origin feature-name.
5. Create a pull request.

Thank you for any and all improvements and contributions!

### License

This repository uses a [GNU General Public License](LICENSE).

If you need a different license in order to contribute, please open an issue to discuss.
