# NeuralForge Atlas — AI Engineering Roadmap

![NeuralForge Atlas](banner.png)

**627 carefully curated GitHub repositories · 16 learning paths · Beginner to Advanced**

NeuralForge Atlas is a practical, independently compiled guide for aspiring AI engineers, ML practitioners, and developers who want to progress from first principles to reliable AI systems. Every resource has a learning level and an original, concise explanation of what you can learn or build with it.

This edition expands the original 500-repository collection with 127 additional public repositories. It includes courses, practical projects, reference implementations, frameworks, engineering tools, and interview preparation.

## Start Here

1. Build programming fluency with **Python & Software Foundations** and develop mathematical intuition with **Math & Statistics**.
2. Train and evaluate baseline models in **Machine Learning**, then build neural networks using **Deep Learning**.
3. Complete a hands-on project from **Projects & Courses**. Learn **LLM Engineering**, add evidence retrieval through **Retrieval & RAG**, and experiment with **Agents** and **MCP**.
4. Before deploying, learn **Evaluation**, **Serving**, **MLOps**, **Data Engineering**, and **Security**. Design for failure cases, privacy, reproducibility, and observability.
5. Explore **Multimodal** when your use case involves images, video, speech or documents. Use **Interview & System Design** to explain your decisions and practice technical scenarios.

**Beginner** = approachable with basic programming; **Intermediate** = assumes working programming and AI knowledge; **Advanced** = systems, specialized research or optimization. These are editorial recommendations, not official prerequisites.

The machine-readable resource index is available in [resources.csv](resources.csv).

## Practical guides

- [12-week learning roadmap](ROADMAP.md) — a step-by-step progression and weekly milestones.
- [Portfolio project briefs](PROJECTS.md) — original build ideas with acceptance checks.
- [Data dictionary](DATA_DICTIONARY.md) — understand the machine-readable index.
- [Maintenance guide](MAINTENANCE.md) — how entries are selected and kept current.
- [Changelog](CHANGELOG.md) — trace meaningful collection updates.

## Contents

- [Python & Software Foundations](#python--software-foundations) (48)
- [Math & Statistics](#math--statistics) (37)
- [Machine Learning](#machine-learning) (44)
- [Deep Learning](#deep-learning) (33)
- [Projects & Courses](#projects--courses) (42)
- [LLM Engineering](#llm-engineering) (47)
- [Retrieval & RAG](#retrieval--rag) (43)
- [Agents](#agents) (43)
- [MCP](#mcp) (30)
- [Evaluation](#evaluation) (37)
- [Serving](#serving) (37)
- [MLOps](#mlops) (38)
- [Data Engineering](#data-engineering) (43)
- [Security](#security) (30)
- [Multimodal](#multimodal) (37)
- [Interview & System Design](#interview--system-design) (38)

## Contribute

Have a resource that helped you build or understand an AI system? Contributions from learners, researchers and engineers are welcome. Open an issue describing the project or submit a pull request with a concise original description, the most relevant learning path, its difficulty, and evidence that the repository is public and not archived. See [CONTRIBUTING.md](CONTRIBUTING.md) for the submission format and validation steps.

## Selection and verification

- The collection contains exactly 627 unique repository IDs and canonical GitHub URLs. The original 500 entries have been preserved; the additional 127 were deduplicated against their IDs and URLs.
- Each repository was independently checked through public GitHub REST repository metadata or REST repository search; the CSV records the UTC verification date and method for each entry.
- This collection was compiled through independent topic-based discovery and editorial selection; it was not assembled by copying another curated list wholesale. Descriptions were written for the purpose of this roadmap.
- Stars and latest-push dates are included only when returned by the public search endpoint. Blank values do not mean zero. Non-archived status is not proof of active maintenance.
- Inclusion is not an endorsement or security audit. Check a resource’s current README, license, dependencies and requirements. Some public examples may require paid external infrastructure, services, or restricted weights; review potential cost before proceeding.
- Linked repositories and all their content remain under their respective licenses and authorship.

## Python & Software Foundations

Learn the language, testing, Git, environments, APIs and reusable application patterns.

1. [python/cpython](https://github.com/python/cpython) — **Beginner**. Reference Python implementation and language tests for understanding how the runtime works.
2. [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) — **Beginner**. Study common algorithms through readable Python implementations.
3. [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) — **Beginner**. Build programming fluency through guided project tutorials.
4. [realpython/python-guide](https://github.com/realpython/python-guide) — **Beginner**. Learn Python idioms, packaging, environments, and everyday development practices.
5. [Asabeneh/30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python) — **Beginner**. Practice Python progressively using a month-long learning sequence.
6. [alexmojaki/futurecoder](https://github.com/alexmojaki/futurecoder) — **Beginner**. Learn introductory Python with interactive exercises and immediate feedback.
7. [talkpython/python-for-absolute-beginners-course](https://github.com/talkpython/python-for-absolute-beginners-course) — **Beginner**. Follow an introductory Python course with runnable examples.
8. [rougier/numpy-100](https://github.com/rougier/numpy-100) — **Beginner**. Develop array-programming intuition with a graded set of NumPy exercises.
9. [numpy/numpy](https://github.com/numpy/numpy) — **Beginner**. Use and explore multidimensional numerical arrays and vectorized operations.
10. [pandas-dev/pandas](https://github.com/pandas-dev/pandas) — **Beginner**. Manipulate structured datasets, time series, and tabular records.
11. [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) — **Beginner**. Create scientific plots and visual analyses in Python.
12. [mwaskom/seaborn](https://github.com/mwaskom/seaborn) — **Beginner**. Explore statistical visualization using a higher-level plotting interface.
13. [jupyter/notebook](https://github.com/jupyter/notebook) — **Beginner**. Work interactively with code, narrative, and outputs in notebooks.
14. [jupyterlab/jupyterlab](https://github.com/jupyterlab/jupyterlab) — **Beginner**. Organize interactive Python analysis and notebooks in a modern workspace.
15. [Akuli/python-tutorial](https://github.com/Akuli/python-tutorial) — **Beginner**. Learn Python syntax and control flow by following incremental examples.
16. [darkprinx/break-the-ice-with-python](https://github.com/darkprinx/break-the-ice-with-python) — **Beginner**. Practice common Python problem patterns through staged exercises.
17. [pola-rs/polars](https://github.com/pola-rs/polars) — **Intermediate**. Learn fast columnar data processing and lazy query execution.
18. [pytest-dev/pytest](https://github.com/pytest-dev/pytest) — **Intermediate**. Write maintainable unit tests and use fixtures to validate Python behavior.
19. [HypothesisWorks/hypothesis](https://github.com/HypothesisWorks/hypothesis) — **Intermediate**. Design property-based tests that explore generated edge cases.
20. [astral-sh/ruff](https://github.com/astral-sh/ruff) — **Intermediate**. Use fast automated formatting and linting to improve Python code quality.
21. [astral-sh/uv](https://github.com/astral-sh/uv) — **Intermediate**. Manage Python dependencies, project environments, and tooling efficiently.
22. [pypa/pip](https://github.com/pypa/pip) — **Intermediate**. Understand package installation and Python dependency management.
23. [pypa/sampleproject](https://github.com/pypa/sampleproject) — **Intermediate**. Study a minimal structure for distributing a Python package.
24. [python/typeshed](https://github.com/python/typeshed) — **Intermediate**. Investigate standardized type annotations for Python libraries.
25. [python/mypy](https://github.com/python/mypy) — **Intermediate**. Catch type-related defects before executing Python programs.
26. [pydantic/pydantic](https://github.com/pydantic/pydantic) — **Intermediate**. Validate structured input and output against typed Python schemas.
27. [fastapi/fastapi](https://github.com/fastapi/fastapi) — **Intermediate**. Build typed web APIs suitable for ML and AI applications.
28. [encode/httpx](https://github.com/encode/httpx) — **Intermediate**. Write synchronous and asynchronous HTTP clients for integrations.
29. [psf/requests](https://github.com/psf/requests) — **Intermediate**. Make HTTP requests and handle API responses in Python.
30. [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) — **Intermediate**. Model relational data and perform database access in Python.
31. [python-poetry/poetry](https://github.com/python-poetry/poetry) — **Intermediate**. Manage Python dependency resolution and package releases.
32. [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) — **Intermediate**. Study an integrated web application stack with an API and database.
33. [docker/compose](https://github.com/docker/compose) — **Intermediate**. Define and run multi-container development environments.
34. [git/git](https://github.com/git/git) — **Intermediate**. Understand the implementation and workflow of distributed source control.
35. [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit) — **Intermediate**. Automate code checks before changes are committed.
36. [tqdm/tqdm](https://github.com/tqdm/tqdm) — **Intermediate**. Add progress indicators to data pipelines and iterative processes.
37. [Textualize/rich](https://github.com/Textualize/rich) — **Intermediate**. Produce readable terminal output, logs, tables, and formatting.
38. [pallets/click](https://github.com/pallets/click) — **Intermediate**. Design command-line interfaces around Python functions.
39. [pallets/flask](https://github.com/pallets/flask) — **Intermediate**. Construct a minimal Python HTTP service and learn request handling.
40. [django/django](https://github.com/django/django) — **Intermediate**. Study application routing, persistence, authentication and deployment patterns.
41. [Kludex/starlette](https://github.com/Kludex/starlette) — **Intermediate**. Build async web services and middleware for Python applications.
42. [aio-libs/aiohttp](https://github.com/aio-libs/aiohttp) — **Intermediate**. Make concurrent HTTP requests and build asynchronous services.
43. [ipython/ipython](https://github.com/ipython/ipython) — **Intermediate**. Experiment interactively with Python and inspect notebook execution behavior.
44. [pypa/pip-tools](https://github.com/pypa/pip-tools) — **Intermediate**. Compile reproducible dependency requirements from package specifications.
45. [python-trio/trio](https://github.com/python-trio/trio) — **Advanced**. Study structured concurrency for reliable asynchronous Python services.
46. [python/peps](https://github.com/python/peps) — **Advanced**. Study the proposals and design rationale behind the Python language.
47. [cython/cython](https://github.com/cython/cython) — **Advanced**. Compile Python-like code for performance-critical numerical workloads.
48. [pybind/pybind11](https://github.com/pybind/pybind11) — **Advanced**. Create Python bindings for C++ components and numerical libraries.

## Math & Statistics

Learn probability, linear algebra, optimization, statistics and the reasoning behind model behavior.

49. [dair-ai/Mathematics-for-ML](https://github.com/dair-ai/Mathematics-for-ML) — **Beginner**. Follow a structured collection of mathematical prerequisites for machine learning.
50. [mml-book/mml-book.github.io](https://github.com/mml-book/mml-book.github.io) — **Beginner**. Study linear algebra, calculus, probability, and optimization for machine learning.
51. [ossu/math](https://github.com/ossu/math) — **Beginner**. Build a self-directed mathematical foundation through organized learning materials.
52. [Experience-Monks/math-as-code](https://github.com/Experience-Monks/math-as-code) — **Beginner**. Relate commonly used mathematical notation to practical code expressions.
53. [fastai/numerical-linear-algebra](https://github.com/fastai/numerical-linear-algebra) — **Beginner**. Explore computational linear algebra through numerical notebooks.
54. [pim-book/programmers-introduction-to-mathematics](https://github.com/pim-book/programmers-introduction-to-mathematics) — **Beginner**. Learn mathematical thinking through programming examples.
55. [rossant/awesome-math](https://github.com/rossant/awesome-math) — **Beginner**. Discover educational references across mathematical subfields.
56. [patrickwalls/mathematicalpython](https://github.com/patrickwalls/mathematicalpython) — **Beginner**. Practice mathematical computation and visualization with Python and Jupyter.
57. [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) — **Beginner**. Learn to present numerical and scientific results effectively.
58. [3b1b/manim](https://github.com/3b1b/manim) — **Beginner**. Explore the code behind animated mathematics explanations to develop visual intuition.
59. [scipy/scipy](https://github.com/scipy/scipy) — **Intermediate**. Use numerical integration, optimization, statistics, and scientific algorithms.
60. [sympy/sympy](https://github.com/sympy/sympy) — **Intermediate**. Perform symbolic algebra, differentiation, and mathematical manipulation.
61. [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels) — **Intermediate**. Fit statistical models and conduct inference and diagnostics.
62. [pymc-devs/pymc](https://github.com/pymc-devs/pymc) — **Intermediate**. Implement Bayesian statistical models and posterior inference.
63. [stan-dev/stan](https://github.com/stan-dev/stan) — **Intermediate**. Study probabilistic modeling and sampling implementations.
64. [pyro-ppl/pyro](https://github.com/pyro-ppl/pyro) — **Intermediate**. Build probabilistic programs with differentiable tensor computations.
65. [pyro-ppl/numpyro](https://github.com/pyro-ppl/numpyro) — **Intermediate**. Develop Bayesian models with JAX-based sampling and inference.
66. [CamDavidsonPilon/Probabilistic-Programming-and-Bayesian-Methods-for-Hackers](https://github.com/CamDavidsonPilon/Probabilistic-Programming-and-Bayesian-Methods-for-Hackers) — **Intermediate**. Work through practical Bayesian inference and probabilistic modeling examples.
67. [neonwatty/machine-learning-refined](https://github.com/neonwatty/machine-learning-refined) — **Intermediate**. Derive machine-learning models from optimization and core mathematics.
68. [tirthajyoti/Stats-Maths-with-Python](https://github.com/tirthajyoti/Stats-Maths-with-Python) — **Intermediate**. Explore statistical, mathematical, and numerical programming practice.
69. [cvxpy/cvxpy](https://github.com/cvxpy/cvxpy) — **Intermediate**. Formulate convex optimization problems using a Python modeling language.
70. [google/or-tools](https://github.com/google/or-tools) — **Intermediate**. Solve routing, scheduling, and other combinatorial optimization problems.
71. [jump-dev/JuMP.jl](https://github.com/jump-dev/JuMP.jl) — **Intermediate**. Express mathematical optimization problems in Julia.
72. [pymc-devs/pytensor](https://github.com/pymc-devs/pytensor) — **Intermediate**. Construct symbolic multidimensional computations for probabilistic models.
73. [jax-ml/jax](https://github.com/jax-ml/jax) — **Intermediate**. Differentiate, compile, and vectorize numerical functions.
74. [tensorflow/probability](https://github.com/tensorflow/probability) — **Intermediate**. Use differentiable probability distributions and statistical modeling components.
75. [meta-pytorch/botorch](https://github.com/meta-pytorch/botorch) — **Intermediate**. Construct Bayesian optimization experiments using probabilistic models.
76. [cornellius-gp/gpytorch](https://github.com/cornellius-gp/gpytorch) — **Intermediate**. Study scalable Gaussian process models in PyTorch.
77. [QuantEcon/QuantEcon.py](https://github.com/QuantEcon/QuantEcon.py) — **Intermediate**. Explore numerical methods for Markov chains and dynamic programming.
78. [py-why/dowhy](https://github.com/py-why/dowhy) — **Intermediate**. Explore explicit causal assumptions and estimate intervention effects.
79. [scipy/scipy-cookbook](https://github.com/scipy/scipy-cookbook) — **Advanced**. Study applied scientific computation examples and recipes.
80. [google-deepmind/mathematics_dataset](https://github.com/google-deepmind/mathematics_dataset) — **Advanced**. Generate mathematical problem examples for evaluating reasoning systems.
81. [ebrahimpichka/awesome-optimization](https://github.com/ebrahimpichka/awesome-optimization) — **Advanced**. Find advanced learning resources on mathematical optimization methods.
82. [MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) — **Advanced**. Study the mathematical foundations underlying reinforcement learning.
83. [joanbruna/MathsDL-spring18](https://github.com/joanbruna/MathsDL-spring18) — **Advanced**. Investigate theoretical topics in deep learning mathematics.
84. [py-why/EconML](https://github.com/py-why/EconML) — **Advanced**. Study heterogeneous treatment-effect estimation using ML.
85. [pymc-devs/pymc-examples](https://github.com/pymc-devs/pymc-examples) — **Advanced**. Run Bayesian modeling examples using probabilistic graphical models.

## Machine Learning

Understand baseline models, feature engineering, evaluation and supervised or unsupervised learning.

86. [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) — **Beginner**. Learn estimator APIs for regression, classification and clustering.
87. [trekhleb/homemade-machine-learning](https://github.com/trekhleb/homemade-machine-learning) — **Beginner**. Explore common ML algorithms through interactive notebooks.
88. [academic/awesome-datascience](https://github.com/academic/awesome-datascience) — **Beginner**. Navigate a broad data-science learning reference.
89. [donnemartin/data-science-ipython-notebooks](https://github.com/donnemartin/data-science-ipython-notebooks) — **Beginner**. Practice statistical and predictive modeling in Python notebooks.
90. [MLEveryday/100-Days-Of-ML-Code](https://github.com/MLEveryday/100-Days-Of-ML-Code) — **Beginner**. Practice ML with Chinese-language learning materials.
91. [ageron/handson-ml3](https://github.com/ageron/handson-ml3) — **Beginner**. Work through hands-on classical ML and neural-network notebooks.
92. [amueller/introduction_to_ml_with_python](https://github.com/amueller/introduction_to_ml_with_python) — **Beginner**. Run introductory supervised and unsupervised machine-learning examples.
93. [rasbt/python-machine-learning-book-3rd-edition](https://github.com/rasbt/python-machine-learning-book-3rd-edition) — **Beginner**. Learn practical model development using textbook-based coding examples.
94. [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) — **Intermediate**. Study recommendation modeling and evaluation methods.
95. [eriklindernoren/ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) — **Intermediate**. Implement standard ML models with NumPy rather than estimator wrappers.
96. [dmlc/xgboost](https://github.com/dmlc/xgboost) — **Intermediate**. Fit and tune gradient-boosted tree models at scale.
97. [shap/shap](https://github.com/shap/shap) — **Intermediate**. Inspect feature effects using Shapley-based explanations.
98. [lightgbm-org/LightGBM](https://github.com/lightgbm-org/LightGBM) — **Intermediate**. Train efficient gradient-boosted trees on large structured datasets.
99. [catboost/catboost](https://github.com/catboost/catboost) — **Intermediate**. Build boosted decision-tree models that handle categorical inputs.
100. [optuna/optuna](https://github.com/optuna/optuna) — **Intermediate**. Optimize model hyperparameters through programmatic search.
101. [scikit-learn-contrib/imbalanced-learn](https://github.com/scikit-learn-contrib/imbalanced-learn) — **Intermediate**. Experiment with resampling and algorithms for imbalanced labels.
102. [scikit-learn-contrib/metric-learn](https://github.com/scikit-learn-contrib/metric-learn) — **Intermediate**. Learn supervised metrics for similarity-aware modeling.
103. [meta/prophet](https://github.com/meta/prophet) — **Intermediate**. Forecast seasonal time series with explicit trend components.
104. [sktime/sktime](https://github.com/sktime/sktime) — **Intermediate**. Compare time-series estimators within a consistent interface.
105. [unit8co/darts](https://github.com/unit8co/darts) — **Intermediate**. Build and evaluate historical time-series forecasting models.
106. [Nixtla/statsforecast](https://github.com/Nixtla/statsforecast) — **Intermediate**. Scale statistical forecasting across collections of time series.
107. [automl/auto-sklearn](https://github.com/automl/auto-sklearn) — **Intermediate**. Study automated estimator and hyperparameter selection.
108. [autogluon/autogluon](https://github.com/autogluon/autogluon) — **Intermediate**. Train automated models across structured and multimodal datasets.
109. [interpretml/interpret](https://github.com/interpretml/interpret) — **Intermediate**. Explore interpretable prediction models and explanation techniques.
110. [marcotcr/lime](https://github.com/marcotcr/lime) — **Intermediate**. Investigate local model explanations around individual predictions.
111. [scikit-learn-contrib/hdbscan](https://github.com/scikit-learn-contrib/hdbscan) — **Intermediate**. Find density-based clusters of varying shapes.
112. [lmcinnes/umap](https://github.com/lmcinnes/umap) — **Intermediate**. Reduce high-dimensional representations for compact embedding analysis.
113. [sebp/scikit-survival](https://github.com/sebp/scikit-survival) — **Intermediate**. Compare survival-analysis estimators and time-to-event performance.
114. [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines) — **Intermediate**. Fit interpretable statistical models for time-to-event data.
115. [pytorch-tabular/pytorch_tabular](https://github.com/pytorch-tabular/pytorch_tabular) — **Intermediate**. Train deep-learning models on structured feature tables.
116. [mljar/mljar-supervised](https://github.com/mljar/mljar-supervised) — **Intermediate**. Benchmark automated supervised learning on tabular datasets.
117. [scikit-multilearn/scikit-multilearn](https://github.com/scikit-multilearn/scikit-multilearn) — **Intermediate**. Model problems that assign multiple labels per observation.
118. [online-ml/river](https://github.com/online-ml/river) — **Intermediate**. Update predictive models incrementally from data streams.
119. [lutzroeder/netron](https://github.com/lutzroeder/netron) — **Intermediate**. Inspect the architecture and tensors of trained models.
120. [lukasmasuch/best-of-ml-python](https://github.com/lukasmasuch/best-of-ml-python) — **Intermediate**. Discover Python ML libraries through a ranked reference.
121. [explosion/spaCy](https://github.com/explosion/spaCy) — **Intermediate**. Build tokenization, tagging and other NLP processing pipelines.
122. [sebastianruder/NLP-progress](https://github.com/sebastianruder/NLP-progress) — **Intermediate**. Compare NLP research tasks, datasets and historical progress.
123. [microsoft/FLAML](https://github.com/microsoft/FLAML) — **Intermediate**. Explore efficient model and hyperparameter selection.
124. [Nixtla/mlforecast](https://github.com/Nixtla/mlforecast) — **Intermediate**. Create forecasting features and train models over many time series.
125. [Nixtla/neuralforecast](https://github.com/Nixtla/neuralforecast) — **Intermediate**. Compare neural forecasting architectures across time-series datasets.
126. [hmmlearn/hmmlearn](https://github.com/hmmlearn/hmmlearn) — **Intermediate**. Learn hidden Markov models for sequential pattern discovery.
127. [scikit-learn-contrib/category_encoders](https://github.com/scikit-learn-contrib/category_encoders) — **Intermediate**. Experiment with categorical feature encoders and preprocessing.
128. [huggingface/datasets](https://github.com/huggingface/datasets) — **Intermediate**. Load, process and version model training datasets.
129. [google-research/google-research](https://github.com/google-research/google-research) — **Advanced**. Read research implementation code for diverse experimental methods.

## Deep Learning

Build neural networks, then study training frameworks and model architectures.

130. [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en) — **Beginner**. Learn deep learning from an interactive textbook with code exercises.
131. [fastai/fastbook](https://github.com/fastai/fastbook) — **Beginner**. Read fast.ai's notebook-form textbook and run examples.
132. [mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning) — **Beginner**. Practice PyTorch through structured beginner exercises.
133. [keras-team/keras](https://github.com/keras-team/keras) — **Beginner**. Prototype common neural architectures through Keras APIs.
134. [aymericdamien/TensorFlow-Examples](https://github.com/aymericdamien/TensorFlow-Examples) — **Beginner**. Experiment with introductory TensorFlow examples.
135. [yunjey/pytorch-tutorial](https://github.com/yunjey/pytorch-tutorial) — **Beginner**. Practice core neural-network patterns with PyTorch examples.
136. [ujjwalkarn/Machine-Learning-Tutorials](https://github.com/ujjwalkarn/Machine-Learning-Tutorials) — **Beginner**. Review selected ML and DL tutorials and introductory resources.
137. [dair-ai/ml-visuals](https://github.com/dair-ai/ml-visuals) — **Beginner**. Use customizable neural-network illustrations in study notes.
138. [pytorch/tutorials](https://github.com/pytorch/tutorials) — **Beginner**. Work through official PyTorch tutorials covering neural model construction.
139. [keras-team/keras-io](https://github.com/keras-team/keras-io) — **Beginner**. Practice Keras workflows through documented model examples.
140. [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) — **Intermediate**. Implement neural models using TensorFlow.
141. [pytorch/pytorch](https://github.com/pytorch/pytorch) — **Intermediate**. Build differentiable tensor programs and train dynamic neural networks.
142. [Lightning-AI/pytorch-lightning](https://github.com/Lightning-AI/pytorch-lightning) — **Intermediate**. Organize model training loops using Lightning.
143. [fastai/fastai](https://github.com/fastai/fastai) — **Intermediate**. Train neural models with high-level fastai abstractions.
144. [WZMIAOMIAO/deep-learning-for-image-processing](https://github.com/WZMIAOMIAO/deep-learning-for-image-processing) — **Intermediate**. Practice visual classification and detection neural architectures.
145. [terryum/awesome-deep-learning-papers](https://github.com/terryum/awesome-deep-learning-papers) — **Intermediate**. Find influential deep-learning papers for foundational reading.
146. [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) — **Intermediate**. Build image-translation models using paired and unpaired training data.
147. [pyg-team/pytorch_geometric](https://github.com/pyg-team/pytorch_geometric) — **Intermediate**. Learn graph neural networks and message-passing layers.
148. [PaddlePaddle/Paddle](https://github.com/PaddlePaddle/Paddle) — **Intermediate**. Develop scalable neural models using PaddlePaddle.
149. [nndl/nndl](https://github.com/nndl/nndl) — **Intermediate**. Study neural-network theory with Chinese-language course materials.
150. [tensorflow/tfjs](https://github.com/tensorflow/tfjs) — **Intermediate**. Train and deploy neural models in JavaScript.
151. [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) — **Intermediate**. Experiment with reinforcement-learning agents in simulations.
152. [floodsung/Deep-Learning-Papers-Reading-Roadmap](https://github.com/floodsung/Deep-Learning-Papers-Reading-Roadmap) — **Intermediate**. Choose important deep-learning papers in a learning sequence.
153. [google-deepmind/optax](https://github.com/google-deepmind/optax) — **Intermediate**. Implement and compare optimizer transformations in JAX.
154. [google/flax](https://github.com/google/flax) — **Intermediate**. Develop neural architectures using JAX-oriented modules.
155. [huggingface/pytorch-image-models](https://github.com/huggingface/pytorch-image-models) — **Intermediate**. Study image backbones, training recipes and transferable representations.
156. [tensorflow/models](https://github.com/tensorflow/models) — **Intermediate**. Explore published model architectures and official TensorFlow examples.
157. [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) — **Advanced**. Trace modern deep learning papers alongside annotated implementations.
158. [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) — **Advanced**. Study distributed large-model training and memory-saving techniques.
159. [hpcaitech/ColossalAI](https://github.com/hpcaitech/ColossalAI) — **Advanced**. Explore parallelization and efficient training for large neural models.
160. [Tencent/ncnn](https://github.com/Tencent/ncnn) — **Advanced**. Deploy optimized neural models to mobile devices.
161. [google-deepmind/dm-haiku](https://github.com/google-deepmind/dm-haiku) — **Advanced**. Build networks through a functional JAX-oriented library.
162. [dgl/dgl](https://github.com/dgl/dgl) — **Advanced**. Implement graph neural networks on structured relational data.

## Projects & Courses

Practice applied AI development through worked examples, tutorials and end-to-end builds.

163. [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) — **Beginner**. Work through introductory ML lessons and exercises.
164. [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) — **Beginner**. Work through AI engineering fundamentals and project-oriented practice.
165. [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) — **Beginner**. Follow a multi-lesson generative AI application course.
166. [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) — **Beginner**. Learn agent concepts and implementation from introductory lessons.
167. [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) — **Beginner**. Build neural networks and language models through educational notebooks.
168. [karpathy/micrograd](https://github.com/karpathy/micrograd) — **Beginner**. Understand backpropagation through a tiny autodiff engine.
169. [huggingface/course](https://github.com/huggingface/course) — **Beginner**. Learn Transformer libraries through the Hugging Face course.
170. [huggingface/agents-course](https://github.com/huggingface/agents-course) — **Beginner**. Build tool-enabled agents through a structured course.
171. [fastai/course22](https://github.com/fastai/course22) — **Beginner**. Run the notebook exercises that accompany the fast.ai course.
172. [Yorko/mlcourse.ai](https://github.com/Yorko/mlcourse.ai) — **Beginner**. Follow an open practical machine learning curriculum.
173. [Avik-Jain/100-Days-Of-ML-Code](https://github.com/Avik-Jain/100-Days-Of-ML-Code) — **Beginner**. Build daily coding habits with predictive modeling examples.
174. [Developer-Y/cs-video-courses](https://github.com/Developer-Y/cs-video-courses) — **Beginner**. Find lecture series for computer-science foundations.
175. [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) — **Intermediate**. Learn core AI techniques with guided examples.
176. [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) — **Intermediate**. Train a small GPT architecture in a compact project.
177. [karpathy/nanochat](https://github.com/karpathy/nanochat) — **Intermediate**. Study a compact end-to-end language model development stack.
178. [huggingface/cookbook](https://github.com/huggingface/cookbook) — **Intermediate**. Follow example recipes for real-world model workflows.
179. [openai/openai-cookbook](https://github.com/openai/openai-cookbook) — **Intermediate**. Explore practical examples for model-based applications.
180. [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) — **Intermediate**. Study practical patterns for context, tools and model use.
181. [google-gemini/cookbook](https://github.com/google-gemini/cookbook) — **Intermediate**. Follow worked examples for multimodal model use.
182. [DataTalksClub/machine-learning-zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) — **Intermediate**. Build and deploy classical ML projects with a structured curriculum.
183. [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) — **Intermediate**. Build hands-on retrieval-augmented applications from a free course.
184. [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) — **Intermediate**. Study prompts, tools and context engineering with examples.
185. [karpathy/char-rnn](https://github.com/karpathy/char-rnn) — **Intermediate**. Study an early character-level recurrent model implementation.
186. [karpathy/makemore](https://github.com/karpathy/makemore) — **Intermediate**. Implement language modeling fundamentals through progressively richer examples.
187. [eugeneyan/applied-ml](https://github.com/eugeneyan/applied-ml) — **Intermediate**. Review technical case studies on applied ML.
188. [NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) — **Intermediate**. Practice prompt-engineering patterns using notebooks.
189. [NirDiamant/agents-towards-production](https://github.com/NirDiamant/agents-towards-production) — **Intermediate**. Develop agent workflows from prototype toward production.
190. [daveebbelaar/ai-cookbook](https://github.com/daveebbelaar/ai-cookbook) — **Intermediate**. Run practical AI engineering example projects.
191. [google/adk-recipes](https://github.com/google/adk-recipes) — **Intermediate**. Learn agent patterns from worked development recipes.
192. [google/gemma.cpp](https://github.com/google/gemma.cpp) — **Intermediate**. Experiment with efficient local Gemma inference.
193. [microsoft/Generative-AI-for-beginners-dotnet](https://github.com/microsoft/Generative-AI-for-beginners-dotnet) — **Intermediate**. Build generative AI applications using .NET lessons.
194. [ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering) — **Intermediate**. Work through LLM application-building lessons and practical examples.
195. [ed-donner/agents](https://github.com/ed-donner/agents) — **Intermediate**. Learn tool-enabled agent development through worked projects.
196. [huggingface/deep-rl-class](https://github.com/huggingface/deep-rl-class) — **Intermediate**. Practice reinforcement learning through a structured course.
197. [dair-ai/ML-Course-Notes](https://github.com/dair-ai/ML-Course-Notes) — **Intermediate**. Review foundational topics with applied ML notes.
198. [openai/spinningup](https://github.com/openai/spinningup) — **Intermediate**. Study reinforcement learning through concise algorithm implementations.
199. [epfml/ML_course](https://github.com/epfml/ML_course) — **Intermediate**. Practice ML principles using university course assignments.
200. [tensorflow/examples](https://github.com/tensorflow/examples) — **Intermediate**. Learn model training and inference from worked TensorFlow applications.
201. [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) — **Advanced**. Study simulated team workflows for AI-assisted development.
202. [deepspeedai/DeepSpeedExamples](https://github.com/deepspeedai/DeepSpeedExamples) — **Advanced**. Explore scalable DeepSpeed training and inference example projects.
203. [meta-llama/llama-cookbook](https://github.com/meta-llama/llama-cookbook) — **Advanced**. Study fine-tuning, inference and integration recipes.
204. [huggingface/alignment-handbook](https://github.com/huggingface/alignment-handbook) — **Advanced**. Study instruction tuning and alignment training recipes.

## LLM Engineering

Understand language-model architecture, tokenization, adaptation and request handling.

205. [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) — **Beginner**. Implement a GPT-like architecture layer by layer in PyTorch.
206. [mlabonne/llm-course](https://github.com/mlabonne/llm-course) — **Beginner**. Follow a practical LLM curriculum with notebook exercises.
207. [ollama/ollama](https://github.com/ollama/ollama) — **Beginner**. Run local language models and experiment with chat APIs.
208. [f/prompts.chat](https://github.com/f/prompts.chat) — **Beginner**. Explore reusable prompt patterns and write your own variations.
209. [open-webui/open-webui](https://github.com/open-webui/open-webui) — **Beginner**. Explore self-hosted interfaces for local and external model endpoints.
210. [janhq/jan](https://github.com/janhq/jan) — **Beginner**. Explore offline desktop access to language models.
211. [datawhalechina/happy-llm](https://github.com/datawhalechina/happy-llm) — **Beginner**. Study language-model construction using Chinese-language examples.
212. [unslothai/unsloth](https://github.com/unslothai/unsloth) — **Intermediate**. Experiment with efficient local language-model training and inference.
213. [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) — **Intermediate**. Fine-tune and adapt diverse language and vision-language models.
214. [huggingface/transformers](https://github.com/huggingface/transformers) — **Intermediate**. Load, adapt and run pretrained Transformer architectures.
215. [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) — **Intermediate**. Optimize model-driven pipelines from declarative components.
216. [huggingface/trl](https://github.com/huggingface/trl) — **Intermediate**. Study post-training and reinforcement-learning workflows for Transformers.
217. [huggingface/peft](https://github.com/huggingface/peft) — **Intermediate**. Adapt larger neural models using parameter-efficient techniques.
218. [QwenLM/Qwen](https://github.com/QwenLM/Qwen) — **Intermediate**. Study the original model series and reference inference examples.
219. [openai/tiktoken](https://github.com/openai/tiktoken) — **Intermediate**. Estimate token usage with a compatible tokenizer.
220. [google/sentencepiece](https://github.com/google/sentencepiece) — **Intermediate**. Train language-independent subword models.
221. [guidance-ai/guidance](https://github.com/guidance-ai/guidance) — **Intermediate**. Constrain and control model generation using structured templates.
222. [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) — **Intermediate**. Generate structured model outputs with token-level constraints.
223. [567-labs/instructor](https://github.com/567-labs/instructor) — **Intermediate**. Validate extracted model output using typed schemas.
224. [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua) — **Intermediate**. Explore prompt compression under context constraints.
225. [karpathy/llm.c](https://github.com/karpathy/llm.c) — **Intermediate**. Study a low-level reference implementation of language model training.
226. [allenai/OLMo](https://github.com/allenai/OLMo) — **Intermediate**. Study open language-model training and inference artifacts.
227. [allenai/open-instruct](https://github.com/allenai/open-instruct) — **Intermediate**. Explore post-training datasets and recipes.
228. [BerriAI/litellm](https://github.com/BerriAI/litellm) — **Intermediate**. Route model requests through a unified gateway.
229. [mudler/LocalAI](https://github.com/mudler/LocalAI) — **Intermediate**. Serve language, vision and audio models through a common local engine.
230. [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) — **Intermediate**. Study a multi-provider self-hosted chat implementation.
231. [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) — **Intermediate**. Compare model resource requirements against local hardware.
232. [meta-llama/llama-models](https://github.com/meta-llama/llama-models) — **Intermediate**. Study reference model architectures and official inference examples.
233. [google-deepmind/gemma](https://github.com/google-deepmind/gemma) — **Intermediate**. Experiment with Gemma models and example implementation code.
234. [huggingface/setfit](https://github.com/huggingface/setfit) — **Intermediate**. Train compact text classifiers from small labeled datasets.
235. [adapter-hub/adapters](https://github.com/adapter-hub/adapters) — **Intermediate**. Experiment with reusable neural adapter modules.
236. [mlabonne/llm-autoeval](https://github.com/mlabonne/llm-autoeval) — **Intermediate**. Study reproducible evaluation of fine-tuned language models.
237. [google/langextract](https://github.com/google/langextract) — **Intermediate**. Extract structured fields from natural-language documents.
238. [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) — **Advanced**. Configure model fine-tuning workflows and training datasets.
239. [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) — **Advanced**. Explore use and evaluation patterns for an open language model family.
240. [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) — **Advanced**. Study mixture-of-experts model architecture and inference implementation.
241. [deepseek-ai/DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) — **Advanced**. Explore open reasoning model evaluation and distillation materials.
242. [huggingface/tokenizers](https://github.com/huggingface/tokenizers) — **Advanced**. Train and inspect efficient subword tokenization algorithms.
243. [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) — **Advanced**. Study large-scale transformer training and parallelism.
244. [EleutherAI/gpt-neox](https://github.com/EleutherAI/gpt-neox) — **Advanced**. Inspect distributed autoregressive language model training.
245. [google-research/t5x](https://github.com/google-research/t5x) — **Advanced**. Study scalable text-to-text model training.
246. [huggingface/nanotron](https://github.com/huggingface/nanotron) — **Advanced**. Explore distributed transformer training from lightweight components.
247. [togethercomputer/RedPajama-Data](https://github.com/togethercomputer/RedPajama-Data) — **Advanced**. Study methods for preparing open language model corpora.
248. [OpenBMB/MiniCPM](https://github.com/OpenBMB/MiniCPM) — **Advanced**. Study compact language-model architecture and deployment.
249. [InternLM/InternLM](https://github.com/InternLM/InternLM) — **Advanced**. Study language-model reasoning and agent integration examples.
250. [deepseek-ai/DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) — **Advanced**. Explore code-model inference and fine-tuning examples.
251. [QwenLM/Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) — **Advanced**. Study model inference and examples for the Qwen3 code-oriented language model family.

## Retrieval & RAG

Build document ingestion, vector search, retrieval, ranking and grounded question answering.

252. [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub) — **Beginner**. Build practical retrieval systems through guided tutorials.
253. [datawhalechina/all-in-rag](https://github.com/datawhalechina/all-in-rag) — **Beginner**. Follow a Chinese-language full-stack RAG tutorial.
254. [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) — **Intermediate**. Experiment with retrieval augmentation techniques in guided notebooks.
255. [run-llama/llama_index](https://github.com/run-llama/llama_index) — **Intermediate**. Learn document-processing primitives for model-backed applications.
256. [milvus-io/milvus](https://github.com/milvus-io/milvus) — **Intermediate**. Index high-dimensional embedding vectors at scale.
257. [deepset-ai/haystack](https://github.com/deepset-ai/haystack) — **Intermediate**. Combine retrievers, generators and document stores in composable pipelines.
258. [chroma-core/chroma](https://github.com/chroma-core/chroma) — **Intermediate**. Use a purpose-built semantic search store for agent memory.
259. [facebookresearch/faiss](https://github.com/facebookresearch/faiss) — **Intermediate**. Compare nearest-neighbor search and vector indexing algorithms.
260. [qdrant/qdrant](https://github.com/qdrant/qdrant) — **Intermediate**. Build vector similarity search services with metadata filtering.
261. [weaviate/weaviate](https://github.com/weaviate/weaviate) — **Intermediate**. Experiment with hybrid retrieval and vector-aware storage.
262. [pgvector/pgvector](https://github.com/pgvector/pgvector) — **Intermediate**. Add embedding similarity search to PostgreSQL.
263. [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) — **Intermediate**. Generate sentence embeddings and neural reranking scores.
264. [FlagOpen/FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) — **Intermediate**. Study embedding and reranker training and inference.
265. [stanford-futuredata/ColBERT](https://github.com/stanford-futuredata/ColBERT) — **Intermediate**. Experiment with late-interaction retrieval architectures.
266. [elastic/elasticsearch](https://github.com/elastic/elasticsearch) — **Intermediate**. Build and tune distributed text and hybrid search services.
267. [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) — **Intermediate**. Serve full-text and vector search workloads.
268. [apache/lucene](https://github.com/apache/lucene) — **Intermediate**. Study information retrieval indexes and scoring implementations.
269. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) — **Intermediate**. Build searchable graphs from code and supporting documents.
270. [infiniflow/ragflow](https://github.com/infiniflow/ragflow) — **Intermediate**. Combine ingestion, retrieval, and model context in an integrated engine.
271. [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) — **Intermediate**. Explore efficient graph-assisted retrieval patterns.
272. [ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai) — **Intermediate**. Extract structured data from the web using model-assisted scraping.
273. [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) — **Intermediate**. Parse PDF layout for downstream AI ingestion.
274. [labring/FastGPT](https://github.com/labring/FastGPT) — **Intermediate**. Prototype knowledge-driven LLM workflows.
275. [Cinnamon/kotaemon](https://github.com/Cinnamon/kotaemon) — **Intermediate**. Study an end-user document chat application and its retrieval stack.
276. [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) — **Intermediate**. Investigate controlled assistants over structured enterprise data.
277. [Canner/WrenAI](https://github.com/Canner/WrenAI) — **Intermediate**. Ground generated SQL in governed semantic context.
278. [arc53/DocsGPT](https://github.com/arc53/DocsGPT) — **Intermediate**. Build enterprise document search and question-answering workflows.
279. [neuml/txtai](https://github.com/neuml/txtai) — **Intermediate**. Build semantic search and language workflows.
280. [xberg-io/xberg](https://github.com/xberg-io/xberg) — **Intermediate**. Extract text and tabular content across document formats.
281. [castorini/pyserini](https://github.com/castorini/pyserini) — **Intermediate**. Build reproducible lexical, dense and hybrid retrieval experiments.
282. [xhluca/bm25s](https://github.com/xhluca/bm25s) — **Intermediate**. Test a lightweight BM25 lexical retrieval implementation.
283. [spotify/annoy](https://github.com/spotify/annoy) — **Intermediate**. Build approximate nearest-neighbor retrieval over stored embeddings.
284. [nmslib/hnswlib](https://github.com/nmslib/hnswlib) — **Intermediate**. Experiment with graph-based vector indexing.
285. [lancedb/lancedb](https://github.com/lancedb/lancedb) — **Intermediate**. Query multimodal embeddings and structured information using a local store.
286. [microsoft/graphrag](https://github.com/microsoft/graphrag) — **Advanced**. Use graph construction and summaries for global document reasoning.
287. [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) — **Advanced**. Experiment with structure-aware retrieval without vector indexing.
288. [The-Vibe-Company/quivr](https://github.com/The-Vibe-Company/quivr) — **Advanced**. Ingest continuously changing content with hybrid retrieval.
289. [getzep/graphiti](https://github.com/getzep/graphiti) — **Advanced**. Maintain time-aware knowledge graphs for model context.
290. [cocoindex-io/cocoindex](https://github.com/cocoindex-io/cocoindex) — **Advanced**. Maintain incremental indexing in evolving agent contexts.
291. [Future-House/paper-qa](https://github.com/Future-House/paper-qa) — **Advanced**. Answer questions grounded in scientific documents with citations.
292. [beir-cellar/beir](https://github.com/beir-cellar/beir) — **Advanced**. Evaluate retriever generalization across heterogeneous retrieval benchmarks.
293. [vespa-engine/vespa](https://github.com/vespa-engine/vespa) — **Advanced**. Implement scalable search mixing structured and vector retrieval.
294. [ehl-markets/R2R](https://github.com/ehl-markets/R2R) — **Advanced**. Integrate a retrieval API into production services.

## Agents

Implement tool use, workflows, state, memory, coordination and human review.

295. [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) — **Beginner**. Follow tutorials from simple conversational bots to multi-agent workflows.
296. [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) — **Beginner**. Experiment with a terminal-based coding agent.
297. [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) — **Beginner**. Find examples of potential agent use cases across industries.
298. [walkinglabs/learn-harness-engineering](https://github.com/walkinglabs/learn-harness-engineering) — **Beginner**. Learn harness engineering through practical introductory material.
299. [agno-agi/agno](https://github.com/agno-agi/agno) — **Intermediate**. Implement agents with state, tools and deployment integrations.
300. [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — **Intermediate**. Implement explicit agent state and transition graphs.
301. [langchain-ai/langchain](https://github.com/langchain-ai/langchain) — **Intermediate**. Compose tools, prompts and agent workflows.
302. [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — **Intermediate**. Coordinate specialist agents with explicit roles.
303. [huggingface/smolagents](https://github.com/huggingface/smolagents) — **Intermediate**. Experiment with compact agents that combine code execution and model tools.
304. [openai/openai-agents-python](https://github.com/openai/openai-agents-python) — **Intermediate**. Develop Python-based agents with tools and tracing.
305. [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) — **Intermediate**. Explore integration patterns for agent workflows in Python.
306. [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) — **Intermediate**. Combine model requests, tools, and plugins in application code.
307. [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) — **Intermediate**. Build type-checked model applications with structured data.
308. [microsoft/agent-framework](https://github.com/microsoft/agent-framework) — **Intermediate**. Build model-driven agents and coordinate multi-step workflows.
309. [google/adk-python](https://github.com/google/adk-python) — **Intermediate**. Build tool-using and multi-agent Python applications.
310. [microsoft/agent-lightning](https://github.com/microsoft/agent-lightning) — **Intermediate**. Explore optimization and training of agent behavior.
311. [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) — **Intermediate**. Build multi-step agents with planning and execution primitives.
312. [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — **Intermediate**. Inspect automated workflows composed of AI assistants.
313. [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) — **Intermediate**. Study role-separated programming agents.
314. [mem0ai/mem0](https://github.com/mem0ai/mem0) — **Intermediate**. Persist relevant user and application context across agent sessions.
315. [langchain4j/langchain4j](https://github.com/langchain4j/langchain4j) — **Intermediate**. Develop JVM-based LLM applications with retrieval capabilities.
316. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — **Intermediate**. Study extensible personal-assistant workflows and persistence.
317. [garrytan/gstack](https://github.com/garrytan/gstack) — **Intermediate**. Practice reviewed agent-assisted engineering workflows.
318. [aaif-goose/goose](https://github.com/aaif-goose/goose) — **Intermediate**. Build and run an extensible coding assistant.
319. [wshobson/agents](https://github.com/wshobson/agents) — **Intermediate**. Explore reusable developer-agent plugin patterns.
320. [agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw) — **Intermediate**. Explore self-hosted personal assistants for communication channels.
321. [ComposioHQ/composio](https://github.com/ComposioHQ/composio) — **Intermediate**. Connect agent tool calls to application integrations.
322. [kestra-io/kestra](https://github.com/kestra-io/kestra) — **Intermediate**. Coordinate durable general-purpose automated workflows.
323. [activepieces/activepieces](https://github.com/activepieces/activepieces) — **Intermediate**. Build visually configured tool-using workflow automations.
324. [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) — **Intermediate**. Build observable tool-using agents with a structured framework.
325. [run-llama/llama-agents](https://github.com/run-llama/llama-agents) — **Intermediate**. Study message-routing patterns for multiple agent components.
326. [jina-ai/agentchain](https://github.com/jina-ai/agentchain) — **Intermediate**. Inspect experimental orchestration of model-driven tool workflows.
327. [langchain-ai/langgraphjs](https://github.com/langchain-ai/langgraphjs) — **Intermediate**. Implement stateful multi-step agent workflows in JavaScript.
328. [camel-ai/camel](https://github.com/camel-ai/camel) — **Intermediate**. Study collaborative agent interaction under structured roles.
329. [camel-ai/owl](https://github.com/camel-ai/owl) — **Intermediate**. Experiment with task-oriented cooperative language agents.
330. [mastra-ai/mastra](https://github.com/mastra-ai/mastra) — **Intermediate**. Build tool-driven agents and model workflows in TypeScript.
331. [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) — **Intermediate**. Inspect automated research assistant implementation.
332. [simstudioai/sim](https://github.com/simstudioai/sim) — **Intermediate**. Translate workflows into persistent background agent services.
333. [letta-ai/letta](https://github.com/letta-ai/letta) — **Advanced**. Experiment with stateful assistants that retain long-term context.
334. [bytedance/deer-flow](https://github.com/bytedance/deer-flow) — **Advanced**. Study execution harnesses for long-running agent projects.
335. [topoteretes/cognee](https://github.com/topoteretes/cognee) — **Advanced**. Structure agent memory using graph-based retrieval.
336. [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw) — **Advanced**. Understand isolated self-hosted assistant containers.
337. [dapr/dapr](https://github.com/dapr/dapr) — **Advanced**. Compose portable workflow and state-processing services.

## MCP

Learn the Model Context Protocol, inspect integrations and build compatible tools.

338. [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) — **Beginner**. Implement MCP clients and servers using the official Python SDK.
339. [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) — **Beginner**. Learn MCP through official reference server implementations.
340. [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) — **Beginner**. Implement protocol-compatible tools and clients in TypeScript.
341. [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) — **Beginner**. Debug protocol capabilities, resources and tool requests interactively.
342. [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) — **Beginner**. Study the official protocol specification and concepts.
343. [microsoft/mcp-for-beginners](https://github.com/microsoft/mcp-for-beginners) — **Beginner**. Follow introductory protocol examples and lessons.
344. [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — **Beginner**. Discover existing Model Context Protocol server examples.
345. [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — **Beginner**. Explore officially maintained Claude Code plugin examples.
346. [modelcontextprotocol/quickstart-resources](https://github.com/modelcontextprotocol/quickstart-resources) — **Beginner**. Follow official protocol quickstart examples in several languages.
347. [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) — **Intermediate**. Build MCP clients and servers using Python abstractions.
348. [upstash/context7](https://github.com/upstash/context7) — **Intermediate**. Provide current library documentation as model context.
349. [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — **Intermediate**. Connect coding assistants to browser debugging tools.
350. [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) — **Intermediate**. Connect browser-control tools through Microsoft's Playwright server.
351. [github/github-mcp-server](https://github.com/github/github-mcp-server) — **Intermediate**. Integrate GitHub workflows using its official MCP server.
352. [modelcontextprotocol/java-sdk](https://github.com/modelcontextprotocol/java-sdk) — **Intermediate**. Build MCP integrations in JVM applications.
353. [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) — **Intermediate**. Create protocol-native integrations in .NET.
354. [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk) — **Intermediate**. Implement concurrent MCP integrations in Go.
355. [modelcontextprotocol/rust-sdk](https://github.com/modelcontextprotocol/rust-sdk) — **Intermediate**. Build strongly typed Rust protocol integrations.
356. [modelcontextprotocol/kotlin-sdk](https://github.com/modelcontextprotocol/kotlin-sdk) — **Intermediate**. Develop protocol tools and clients on Kotlin.
357. [modelcontextprotocol/swift-sdk](https://github.com/modelcontextprotocol/swift-sdk) — **Intermediate**. Implement MCP integrations using Swift.
358. [modelcontextprotocol/php-sdk](https://github.com/modelcontextprotocol/php-sdk) — **Intermediate**. Build MCP-compatible tool services in PHP.
359. [mark3labs/mcp-go](https://github.com/mark3labs/mcp-go) — **Intermediate**. Develop protocol-native integrations in Go.
360. [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) — **Intermediate**. Experiment with application connections to protocol servers.
361. [n8n-io/n8n](https://github.com/n8n-io/n8n) — **Intermediate**. Build visual automations with executable code blocks and integrations.
362. [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) — **Intermediate**. Index local implementation context in a persistent code graph.
363. [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) — **Intermediate**. Learn how MCP server metadata, publication and discovery are structured.
364. [cloudflare/agents](https://github.com/cloudflare/agents) — **Intermediate**. Build durable AI agents and MCP-enabled integrations on a runtime platform.
365. [neondatabase/mcp-server-neon](https://github.com/neondatabase/mcp-server-neon) — **Intermediate**. Connect agents with database operations through a protocol server.
366. [Azure/MCP](https://github.com/Azure/MCP) — **Intermediate**. Study official Azure cloud tools exposed through Model Context Protocol.
367. [mksglu/context-mode](https://github.com/mksglu/context-mode) — **Advanced**. Experiment with sandboxed indexing of agent tool output.

## Evaluation

Measure output quality, model behavior, inference performance and production application telemetry.

368. [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) — **Intermediate**. Run repeatable comparisons across model configurations and prompts.
369. [confident-ai/deepeval](https://github.com/confident-ai/deepeval) — **Intermediate**. Define automated tests for application-level model outputs.
370. [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) — **Intermediate**. Measure grounding and retrieval-system behavior.
371. [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) — **Intermediate**. Compare language models over established benchmark tasks.
372. [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) — **Intermediate**. Test LLM-backed agents and identify performance regressions.
373. [evidentlyai/evidently](https://github.com/evidentlyai/evidently) — **Intermediate**. Monitor input distributions and evaluate model outputs over time.
374. [deepchecks/deepchecks](https://github.com/deepchecks/deepchecks) — **Intermediate**. Check model and data quality across development and deployment.
375. [langfuse/langfuse](https://github.com/langfuse/langfuse) — **Intermediate**. Trace model requests and inspect prompt and evaluation results.
376. [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) — **Intermediate**. Link tracing to model output and retrieval evaluation.
377. [truera/trulens](https://github.com/truera/trulens) — **Intermediate**. Measure model application quality with configurable feedback functions.
378. [huggingface/evaluate](https://github.com/huggingface/evaluate) — **Intermediate**. Reuse task-specific metrics and evaluation utilities.
379. [braintrustdata/braintrust-sdk-javascript](https://github.com/braintrustdata/braintrust-sdk-javascript) — **Intermediate**. Integrate model-app traces and experiment comparisons into JavaScript projects.
380. [openlit/openlit](https://github.com/openlit/openlit) — **Intermediate**. Instrument model applications with telemetry and resource metrics.
381. [AgentOps-AI/agentops](https://github.com/AgentOps-AI/agentops) — **Intermediate**. Track agent execution traces for debugging and comparison.
382. [langchain-ai/openevals](https://github.com/langchain-ai/openevals) — **Intermediate**. Evaluate model-application outputs with reusable evaluator components.
383. [allenai/olmes](https://github.com/allenai/olmes) — **Intermediate**. Explore evaluation standards for language-model comparison.
384. [google-research/bleurt](https://github.com/google-research/bleurt) — **Intermediate**. Study a learned metric for comparing generated text against references.
385. [openai/evals](https://github.com/openai/evals) — **Advanced**. Define benchmark datasets and reusable model evaluation tasks.
386. [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — **Advanced**. Run controlled evaluations using configurable task and scoring components.
387. [stanford-crfm/helm](https://github.com/stanford-crfm/helm) — **Advanced**. Compare models under a standardized multi-metric evaluation scheme.
388. [huggingface/lighteval](https://github.com/huggingface/lighteval) — **Advanced**. Evaluate language models with configurable task sets.
389. [lm-sys/FastChat](https://github.com/lm-sys/FastChat) — **Advanced**. Study model comparison tooling and conversation serving.
390. [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) — **Advanced**. Evaluate software engineering agents on real repository issues.
391. [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) — **Advanced**. Study an agent for resolving software-engineering tasks.
392. [openai/simple-evals](https://github.com/openai/simple-evals) — **Advanced**. Inspect compact evaluation implementations for language models.
393. [mlcommons/inference](https://github.com/mlcommons/inference) — **Advanced**. Study standardized ML inference performance benchmarks.
394. [mlcommons/training](https://github.com/mlcommons/training) — **Advanced**. Inspect standardized training-performance workloads.
395. [microsoft/promptflow](https://github.com/microsoft/promptflow) — **Advanced**. Prototype, trace and compare language-model application flows.
396. [hendrycks/test](https://github.com/hendrycks/test) — **Advanced**. Inspect a benchmark spanning academic subject knowledge.
397. [Arena-OSS/arena-hard-auto](https://github.com/Arena-OSS/arena-hard-auto) — **Advanced**. Compare instruction-following models on challenging prompts.
398. [tatsu-lab/alpaca_eval](https://github.com/tatsu-lab/alpaca_eval) — **Advanced**. Study automated comparisons of instruction-following model outputs.
399. [huggingface/open-r1](https://github.com/huggingface/open-r1) — **Advanced**. Study reproducible reasoning model training and evaluation experiments.
400. [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) — **Advanced**. Compare reinforcement-learning agents using standardized environment interfaces.
401. [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo) — **Advanced**. Evaluate policies in multi-agent reinforcement environments.
402. [allenai/reward-bench](https://github.com/allenai/reward-bench) — **Advanced**. Compare reward model preference accuracy against standardized datasets.
403. [bigcode-project/bigcode-evaluation-harness](https://github.com/bigcode-project/bigcode-evaluation-harness) — **Advanced**. Run benchmarks for model-generated source code.
404. [huggingface/optimum-benchmark](https://github.com/huggingface/optimum-benchmark) — **Advanced**. Compare model execution performance across runtime configurations.

## Serving

Package and optimize model inference across hardware and deployment environments.

405. [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm) — **Intermediate**. Compile model inference for different hardware platforms.
406. [mlc-ai/web-llm](https://github.com/mlc-ai/web-llm) — **Intermediate**. Run language-model inference in a compatible browser.
407. [huggingface/optimum](https://github.com/huggingface/optimum) — **Intermediate**. Export and optimize transformer models for compatible runtimes.
408. [ml-explore/mlx-examples](https://github.com/ml-explore/mlx-examples) — **Intermediate**. Study practical machine-learning examples on Apple Silicon.
409. [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) — **Intermediate**. Load, adapt and run language models on supported Apple devices.
410. [ggml-org/ggml](https://github.com/ggml-org/ggml) — **Intermediate**. Study tensor kernels and quantized local model execution.
411. [safetensors/safetensors](https://github.com/safetensors/safetensors) — **Intermediate**. Learn safe tensor serialization and efficient checkpoint access.
412. [huggingface/accelerate](https://github.com/huggingface/accelerate) — **Intermediate**. Coordinate distributed training and mixed-precision execution.
413. [bitsandbytes-foundation/bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) — **Intermediate**. Explore low-precision model weights and optimizer states.
414. [kserve/kserve](https://github.com/kserve/kserve) — **Intermediate**. Deploy models with scalable service abstraction on Kubernetes.
415. [SeldonIO/MLServer](https://github.com/SeldonIO/MLServer) — **Intermediate**. Serve ML models with standardized inference interfaces.
416. [ray-project/ray](https://github.com/ray-project/ray) — **Intermediate**. Run distributed application and model workloads.
417. [NVIDIA/Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer) — **Intermediate**. Explore quantization and compression for large model inference.
418. [gpustack/gpustack](https://github.com/gpustack/gpustack) — **Intermediate**. Manage inference deployments across available compute hosts.
419. [lmstudio-ai/lmstudio-js](https://github.com/lmstudio-ai/lmstudio-js) — **Intermediate**. Integrate locally hosted models into JavaScript applications.
420. [huggingface/text-embeddings-inference](https://github.com/huggingface/text-embeddings-inference) — **Intermediate**. Serve embedding models through a production inference interface.
421. [pytorch/ao](https://github.com/pytorch/ao) — **Intermediate**. Study quantization and sparsity techniques for PyTorch.
422. [onnx/onnx](https://github.com/onnx/onnx) — **Intermediate**. Exchange trained models across compatible ML runtimes.
423. [vllm-project/vllm](https://github.com/vllm-project/vllm) — **Advanced**. Optimize batched model serving and GPU memory usage.
424. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) — **Advanced**. Run quantized transformer inference using portable C++ runtimes.
425. [sgl-project/sglang](https://github.com/sgl-project/sglang) — **Advanced**. Optimize batched generation and structured language-model programs.
426. [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — **Advanced**. Compile and optimize language-model inference for supported GPUs.
427. [triton-inference-server/server](https://github.com/triton-inference-server/server) — **Advanced**. Host concurrent inference workloads across different model backends.
428. [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime) — **Advanced**. Execute interoperable neural models on diverse hardware.
429. [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) — **Advanced**. Accelerate inference through model optimization and hardware-specific execution.
430. [apache/tvm](https://github.com/apache/tvm) — **Advanced**. Learn model compilation and accelerator-specific operator optimization.
431. [NVIDIA/TensorRT](https://github.com/NVIDIA/TensorRT) — **Advanced**. Optimize neural network execution for NVIDIA hardware.
432. [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) — **Advanced**. Inspect GPU matrix multiplication and neural network kernel templates.
433. [triton-lang/triton](https://github.com/triton-lang/triton) — **Advanced**. Write efficient custom GPU kernels for deep-learning operations.
434. [pytorch/executorch](https://github.com/pytorch/executorch) — **Advanced**. Deploy PyTorch models to resource-constrained environments.
435. [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) — **Advanced**. Study memory-efficient attention kernel implementations.
436. [vllm-project/production-stack](https://github.com/vllm-project/production-stack) — **Advanced**. Study infrastructure for scalable vLLM deployments.
437. [deepspeedai/DeepSpeed-MII](https://github.com/deepspeedai/DeepSpeed-MII) — **Advanced**. Study model serving and inference optimization built on DeepSpeed.
438. [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer) — **Advanced**. Study GPU kernels for efficient language-model inference.
439. [NVIDIA/TransformerEngine](https://github.com/NVIDIA/TransformerEngine) — **Advanced**. Accelerate Transformer training with lower-precision computation.
440. [facebookresearch/xformers](https://github.com/facebookresearch/xformers) — **Advanced**. Explore efficient implementations of Transformer attention mechanisms.
441. [meta-pytorch/gpt-fast](https://github.com/meta-pytorch/gpt-fast) — **Advanced**. Study compact high-performance Transformer generation implementation.

## MLOps

Create traceable training pipelines, experiment tracking, deployments and operational monitoring.

442. [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) — **Beginner**. Follow a practical course on operating ML systems.
443. [pycaret/pycaret](https://github.com/pycaret/pycaret) — **Beginner**. Prototype supervised models using automated ML tools.
444. [GokuMohandas/mlops-course](https://github.com/GokuMohandas/mlops-course) — **Beginner**. Work through practical ML development and deployment concepts.
445. [GokuMohandas/Made-With-ML](https://github.com/GokuMohandas/Made-With-ML) — **Intermediate**. Study production ML development, testing and deployment.
446. [mlflow/mlflow](https://github.com/mlflow/mlflow) — **Intermediate**. Track experiments, artifacts and model registry records.
447. [wandb/wandb](https://github.com/wandb/wandb) — **Intermediate**. Track training experiments and monitor model development.
448. [bentoml/BentoML](https://github.com/bentoml/BentoML) — **Intermediate**. Package model services and asynchronous inference jobs.
449. [feast-dev/feast](https://github.com/feast-dev/feast) — **Intermediate**. Create reusable online and offline model features.
450. [clearml/clearml](https://github.com/clearml/clearml) — **Intermediate**. Track training experiments and orchestrate model pipelines.
451. [HumanSignal/label-studio](https://github.com/HumanSignal/label-studio) — **Intermediate**. Manage multimodal annotation tasks with standardized output.
452. [EthicalML/awesome-production-machine-learning](https://github.com/EthicalML/awesome-production-machine-learning) — **Intermediate**. Navigate a reference list of tools for production ML.
453. [Avaiga/taipy](https://github.com/Avaiga/taipy) — **Intermediate**. Create production-oriented dashboards around data algorithms.
454. [dagster-io/dagster](https://github.com/dagster-io/dagster) — **Intermediate**. Orchestrate data assets and monitor materialization.
455. [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) — **Intermediate**. Expose open language models through compatible service APIs.
456. [fivetran/great_expectations](https://github.com/fivetran/great_expectations) — **Intermediate**. Validate data expectations as part of pipelines.
457. [aws/amazon-sagemaker-examples](https://github.com/aws/amazon-sagemaker-examples) — **Intermediate**. Explore example workflows for a managed ML platform.
458. [chiphuyen/machine-learning-systems-design](https://github.com/chiphuyen/machine-learning-systems-design) — **Intermediate**. Practice ML systems design decisions with exercises.
459. [Netflix/metaflow](https://github.com/Netflix/metaflow) — **Intermediate**. Manage data science workflows and production deployments.
460. [aimhubio/aim](https://github.com/aimhubio/aim) — **Intermediate**. Inspect experiment metrics and compare model training runs.
461. [zenml-io/zenml](https://github.com/zenml-io/zenml) — **Intermediate**. Build reproducible AI pipelines using portable orchestration.
462. [PacktPublishing/LLM-Engineers-Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) — **Intermediate**. Study end-to-end LLM application development examples.
463. [ashleve/lightning-hydra-template](https://github.com/ashleve/lightning-hydra-template) — **Intermediate**. Set up reproducible PyTorch training experiments.
464. [argilla-io/argilla](https://github.com/argilla-io/argilla) — **Intermediate**. Collaborate on high-quality dataset construction and review.
465. [SwanHubX/SwanLab](https://github.com/SwanHubX/SwanLab) — **Intermediate**. Visualize training metrics and track AI experiments.
466. [itsdecodingai/llm-twin-course](https://github.com/itsdecodingai/llm-twin-course) — **Intermediate**. Build a production-oriented LLM system with retrieval and LLMOps patterns.
467. [iterative/cml](https://github.com/iterative/cml) — **Intermediate**. Run continuous ML workflows and attach metrics to development reviews.
468. [prometheus/prometheus](https://github.com/prometheus/prometheus) — **Intermediate**. Collect and query service metrics for production model systems.
469. [grafana/grafana](https://github.com/grafana/grafana) — **Intermediate**. Create dashboards for model services and infrastructure telemetry.
470. [open-telemetry/opentelemetry-python](https://github.com/open-telemetry/opentelemetry-python) — **Intermediate**. Instrument Python applications with portable traces and metrics.
471. [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) — **Intermediate**. Learn orchestration primitives for production AI containers.
472. [helm/helm](https://github.com/helm/helm) — **Intermediate**. Package reproducible deployment manifests.
473. [stas00/ml-engineering](https://github.com/stas00/ml-engineering) — **Advanced**. Study practical training and engineering concerns in a technical open book.
474. [harvard-edge/cs249r_book](https://github.com/harvard-edge/cs249r_book) — **Advanced**. Study scalable ML systems and emerging workloads.
475. [argoproj/argo-workflows](https://github.com/argoproj/argo-workflows) — **Advanced**. Schedule containerized DAG workflows on Kubernetes.
476. [skypilot-org/skypilot](https://github.com/skypilot-org/skypilot) — **Advanced**. Coordinate ML compute workloads across infrastructure.
477. [flyteorg/flyte](https://github.com/flyteorg/flyte) — **Advanced**. Orchestrate distributed typed ML workflows in Python.
478. [SeldonIO/seldon-core](https://github.com/SeldonIO/seldon-core) — **Advanced**. Manage inference deployment and model monitoring on Kubernetes.
479. [kubeflow/pipelines](https://github.com/kubeflow/pipelines) — **Advanced**. Define and execute reproducible ML pipelines.

## Data Engineering

Ingest, transform, version and validate datasets and production data streams.

480. [DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) — **Beginner**. Complete a course on building production-style data pipelines.
481. [DataExpert-io/data-engineer-handbook](https://github.com/DataExpert-io/data-engineer-handbook) — **Beginner**. Use a learning reference for core data engineering topics.
482. [andkret/Cookbook](https://github.com/andkret/Cookbook) — **Beginner**. Study a reference guide to data engineering concepts.
483. [Data-Centric-AI-Community/fg-data-profiling](https://github.com/Data-Centric-AI-Community/fg-data-profiling) — **Beginner**. Generate quick descriptive profiles for data quality exploration.
484. [danielbeach/data-engineering-practice](https://github.com/danielbeach/data-engineering-practice) — **Beginner**. Practice data engineering implementation tasks.
485. [apache/airflow](https://github.com/apache/airflow) — **Intermediate**. Schedule repeatable data and ML workflows.
486. [airbytehq/airbyte](https://github.com/airbytehq/airbyte) — **Intermediate**. Synchronize operational sources with warehouses and storage.
487. [cvat-ai/cvat](https://github.com/cvat-ai/cvat) — **Intermediate**. Label images, video and other datasets for supervised training.
488. [cleanlab/cleanlab](https://github.com/cleanlab/cleanlab) — **Intermediate**. Detect problematic labels and other data-quality issues.
489. [apache/spark](https://github.com/apache/spark) — **Intermediate**. Run distributed transformations and feature-engineering jobs.
490. [apache/kafka](https://github.com/apache/kafka) — **Intermediate**. Operate append-only event streaming workflows.
491. [duckdb/duckdb](https://github.com/duckdb/duckdb) — **Intermediate**. Query analytical data with an embedded database.
492. [dbt-labs/dbt](https://github.com/dbt-labs/dbt) — **Intermediate**. Build versioned SQL transformation models with tests.
493. [dlt-hub/dlt](https://github.com/dlt-hub/dlt) — **Intermediate**. Load data into analytics systems from Python pipelines.
494. [apache/beam](https://github.com/apache/beam) — **Intermediate**. Express portable batch and streaming processing applications.
495. [apache/flink](https://github.com/apache/flink) — **Intermediate**. Implement stateful distributed stream processing.
496. [apache/iceberg](https://github.com/apache/iceberg) — **Intermediate**. Study interoperable table metadata and snapshot management.
497. [delta-io/delta](https://github.com/delta-io/delta) — **Intermediate**. Manage transactional tables for analytical data lakes.
498. [apache/parquet-format](https://github.com/apache/parquet-format) — **Intermediate**. Learn the columnar storage format used in analytical data processing.
499. [apache/arrow](https://github.com/apache/arrow) — **Intermediate**. Exchange columnar data efficiently across computation systems.
500. [treeverse/dvc](https://github.com/treeverse/dvc) — **Intermediate**. Version datasets and training artifacts with reproducible pipelines.
501. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) — **Intermediate**. Collect web content as structured input to agent pipelines.
502. [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) — **Intermediate**. Orchestrate and retry Python data workflows.
503. [vectordotdev/vector](https://github.com/vectordotdev/vector) — **Intermediate**. Collect and route high-volume telemetry data.
504. [kedro-org/kedro](https://github.com/kedro-org/kedro) — **Intermediate**. Organize data transformations into reproducible Python pipelines.
505. [PRQL/prql](https://github.com/PRQL/prql) — **Intermediate**. Express data transformations in a composable query language.
506. [mage-ai/mage-ai](https://github.com/mage-ai/mage-ai) — **Intermediate**. Build and run transformation and integration workflows.
507. [Zipstack/unstract](https://github.com/Zipstack/unstract) — **Intermediate**. Turn unstructured documents into records suitable for ETL.
508. [jitsucom/jitsu](https://github.com/jitsucom/jitsu) — **Intermediate**. Collect event data for analytics and downstream processing.
509. [awslabs/deequ](https://github.com/awslabs/deequ) — **Intermediate**. Assert measurable data-quality constraints in Spark.
510. [nextflow-io/nextflow](https://github.com/nextflow-io/nextflow) — **Intermediate**. Build portable data-driven compute workflows.
511. [argilla-io/distilabel](https://github.com/argilla-io/distilabel) — **Intermediate**. Generate and process synthetic feedback and training datasets.
512. [apache/devlake](https://github.com/apache/devlake) — **Intermediate**. Collect development-system telemetry for analytics.
513. [apache/datafusion](https://github.com/apache/datafusion) — **Intermediate**. Study fast extensible query execution for columnar data.
514. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) — **Intermediate**. Study high-performance analytical database storage and queries.
515. [trinodb/trino](https://github.com/trinodb/trino) — **Intermediate**. Run distributed analytical queries across heterogeneous data sources.
516. [apache/hudi](https://github.com/apache/hudi) — **Intermediate**. Explore incremental ingestion and versioned lakehouse tables.
517. [sqlfluff/sqlfluff](https://github.com/sqlfluff/sqlfluff) — **Intermediate**. Enforce consistent SQL code quality in transformation jobs.
518. [unionai-oss/pandera](https://github.com/unionai-oss/pandera) — **Intermediate**. Validate dataset schemas and constraints across dataframe libraries.
519. [NVIDIA-NeMo/DataDesigner](https://github.com/NVIDIA-NeMo/DataDesigner) — **Intermediate**. Build synthetic datasets using configurable data generation.
520. [OpenDCAI/DataFlow](https://github.com/OpenDCAI/DataFlow) — **Advanced**. Compose model-assisted data preparation pipelines.
521. [pachyderm/pachyderm](https://github.com/pachyderm/pachyderm) — **Advanced**. Version datasets and track data pipeline changes.
522. [huggingface/datatrove](https://github.com/huggingface/datatrove) — **Advanced**. Prepare and filter large model-training corpora using reusable stages.

## Security

Design safeguards for secrets, privacy, dependencies, model inputs and AI application security.

523. [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) — **Intermediate**. Implement configurable safety policies for model dialogue.
524. [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) — **Intermediate**. Validate structured outputs using explicit constraints.
525. [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) — **Intermediate**. Detect and redact personal information in application data before ingestion.
526. [NVIDIA/garak](https://github.com/NVIDIA/garak) — **Intermediate**. Probe language models for failure modes and assess defensive safeguards.
527. [protectai/modelscan](https://github.com/protectai/modelscan) — **Intermediate**. Scan serialized machine-learning artifacts before loading.
528. [microsoft/PyRIT](https://github.com/microsoft/PyRIT) — **Intermediate**. Evaluate model application safeguards in authorized controlled tests.
529. [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) — **Intermediate**. Read guidance on common risks in language-model application design.
530. [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) — **Intermediate**. Review secure application development and authentication practices.
531. [OWASP/ASVS](https://github.com/OWASP/ASVS) — **Intermediate**. Use a checklist for verifying application security controls.
532. [semgrep/semgrep](https://github.com/semgrep/semgrep) — **Intermediate**. Run static analysis rules during development.
533. [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) — **Intermediate**. Detect accidentally committed credentials.
534. [aquasecurity/trivy](https://github.com/aquasecurity/trivy) — **Intermediate**. Check containers and dependencies for known vulnerabilities.
535. [sigstore/cosign](https://github.com/sigstore/cosign) — **Intermediate**. Verify artifact signatures and provenance.
536. [anchore/grype](https://github.com/anchore/grype) — **Intermediate**. Review container and package vulnerability findings.
537. [pypa/pip-audit](https://github.com/pypa/pip-audit) — **Intermediate**. Audit Python dependencies against known vulnerabilities.
538. [open-policy-agent/opa](https://github.com/open-policy-agent/opa) — **Intermediate**. Enforce application policy using declarative rules.
539. [Infisical/infisical](https://github.com/Infisical/infisical) — **Intermediate**. Manage access to secrets and application credentials.
540. [hashicorp/vault](https://github.com/hashicorp/vault) — **Intermediate**. Study secret management and credential lifecycle controls.
541. [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) — **Intermediate**. Review agent skill definitions for security concerns.
542. [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — **Intermediate**. Analyze group fairness metrics in predictive systems.
543. [PyCQA/bandit](https://github.com/PyCQA/bandit) — **Intermediate**. Scan Python source code for common security problems.
544. [ossf/scorecard](https://github.com/ossf/scorecard) — **Intermediate**. Assess software supply-chain security practices for open-source projects.
545. [google/osv-scanner](https://github.com/google/osv-scanner) — **Intermediate**. Check dependency inventories against public vulnerability records.
546. [OWASP/www-project-api-security](https://github.com/OWASP/www-project-api-security) — **Intermediate**. Study recommended controls for protecting service APIs.
547. [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) — **Intermediate**. Study bias measurement and mitigation algorithms for ML.
548. [trailofbits/fickling](https://github.com/trailofbits/fickling) — **Advanced**. Inspect pickle serialization for risky operations.
549. [OpenMined/PySyft](https://github.com/OpenMined/PySyft) — **Advanced**. Explore privacy-preserving distributed data analysis.
550. [google/differential-privacy](https://github.com/google/differential-privacy) — **Advanced**. Build statistics with formal privacy guarantees.
551. [tensorflow/privacy](https://github.com/tensorflow/privacy) — **Advanced**. Experiment with privacy-preserving neural network training.
552. [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) — **Advanced**. Study differentially private training in PyTorch.

## Multimodal

Work with text, visual inputs, audio, document parsing and generative media.

553. [opencv/opencv](https://github.com/opencv/opencv) — **Beginner**. Build image-processing and visual recognition fundamentals.
554. [spmallick/learnopencv](https://github.com/spmallick/learnopencv) — **Beginner**. Learn practical computer vision through C++ and Python examples.
555. [openai/whisper](https://github.com/openai/whisper) — **Intermediate**. Transcribe speech and compare recognition behavior across audio examples.
556. [NVIDIA-NeMo/Speech](https://github.com/NVIDIA-NeMo/Speech) — **Intermediate**. Explore speech recognition, synthesis and speech-model tooling.
557. [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) — **Intermediate**. Experiment with prompt-directed image segmentation.
558. [facebookresearch/sam2](https://github.com/facebookresearch/sam2) — **Intermediate**. Study visual segmentation across images and video.
559. [openai/CLIP](https://github.com/openai/CLIP) — **Intermediate**. Compare learned image and text representations.
560. [mlfoundations/open_clip](https://github.com/mlfoundations/open_clip) — **Intermediate**. Train and evaluate open implementations of contrastive vision-language models.
561. [huggingface/diffusers](https://github.com/huggingface/diffusers) — **Intermediate**. Build image, video and audio generation pipelines with diffusion architectures.
562. [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) — **Intermediate**. Train and evaluate visual object detection and segmentation models.
563. [roboflow/supervision](https://github.com/roboflow/supervision) — **Intermediate**. Compose computer vision post-processing and annotation utilities.
564. [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) — **Intermediate**. Build perception pipelines for streaming sensor and media inputs.
565. [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) — **Intermediate**. Extract text from document images using OCR.
566. [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR) — **Intermediate**. Experiment with multilingual optical character recognition.
567. [facebookresearch/detectron2](https://github.com/facebookresearch/detectron2) — **Intermediate**. Build and evaluate object detection and segmentation architectures.
568. [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection) — **Intermediate**. Experiment with configurable object detection research frameworks.
569. [open-mmlab/mmsegmentation](https://github.com/open-mmlab/mmsegmentation) — **Intermediate**. Study semantic segmentation models and training pipelines.
570. [open-mmlab/mmpose](https://github.com/open-mmlab/mmpose) — **Intermediate**. Train and evaluate keypoint and pose-estimation models.
571. [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) — **Intermediate**. Prepare structured document content for model applications.
572. [docling-project/docling](https://github.com/docling-project/docling) — **Intermediate**. Convert document formats into consistent machine-readable representations.
573. [opendatalab/MinerU](https://github.com/opendatalab/MinerU) — **Intermediate**. Parse complex documents into downstream model-ready formats.
574. [datalab-to/surya](https://github.com/datalab-to/surya) — **Intermediate**. Experiment with OCR, layout and reading-order recognition.
575. [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) — **Intermediate**. Run efficient local speech recognition in C and C++.
576. [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) — **Intermediate**. Experiment with accelerated Whisper transcription.
577. [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain) — **Intermediate**. Study speech-processing research implementations.
578. [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) — **Intermediate**. Deploy speech recognition and synthesis using ONNX runtimes.
579. [librosa/librosa](https://github.com/librosa/librosa) — **Intermediate**. Extract acoustic features and analyze audio signals.
580. [pytorch/audio](https://github.com/pytorch/audio) — **Intermediate**. Learn audio transformations and speech model utilities.
581. [JIA-Lab-research/MGM](https://github.com/JIA-Lab-research/MGM) — **Intermediate**. Inspect data and architecture for multimodal generative models.
582. [pytorch/vision](https://github.com/pytorch/vision) — **Intermediate**. Build neural vision datasets, models and transforms.
583. [scikit-image/scikit-image](https://github.com/scikit-image/scikit-image) — **Intermediate**. Process images with standard scientific Python routines.
584. [IDEA-Research/GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) — **Intermediate**. Experiment with object detection guided by text descriptions.
585. [microsoft/unilm](https://github.com/microsoft/unilm) — **Intermediate**. Study text, vision and document understanding models.
586. [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) — **Intermediate**. Assemble node-based diffusion inference workflows.
587. [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) — **Advanced**. Study visual instruction tuning and multimodal conversation.
588. [OpenGVLab/InternVL](https://github.com/OpenGVLab/InternVL) — **Advanced**. Explore vision-language architectures and training recipes.
589. [QwenLM/Qwen3-VL](https://github.com/QwenLM/Qwen3-VL) — **Advanced**. Study language-model inference for visual question answering and related multimodal tasks.

## Interview & System Design

Practice programming and distributed-system design; translate projects into interview-ready explanations.

590. [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) — **Beginner**. Follow a structured preparation path for software engineering interviews.
591. [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) — **Beginner**. Learn large-scale system architecture through explanations and design exercises.
592. [trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms) — **Beginner**. Review fundamental data structures and algorithms with annotated implementations.
593. [kamyu104/LeetCode-Solutions](https://github.com/kamyu104/LeetCode-Solutions) — **Beginner**. Practice algorithmic problems through an extensive solution collection.
594. [yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook) — **Beginner**. Prepare for technical interviews using structured topic guides and practice advice.
595. [yangshun/front-end-interview-handbook](https://github.com/yangshun/front-end-interview-handbook) — **Beginner**. Strengthen web engineering fundamentals and interview knowledge.
596. [TheAlgorithms/Java](https://github.com/TheAlgorithms/Java) — **Beginner**. Study algorithm implementations in Java for language-independent problem solving.
597. [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) — **Beginner**. Practice programming fundamentals through open interactive curricula.
598. [public-apis/public-apis](https://github.com/public-apis/public-apis) — **Beginner**. Explore public API options for building portfolio projects and integrations.
599. [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) — **Beginner**. Find freely available programming books organized by subject and language.
600. [alirezadir/AIMLInterviews](https://github.com/alirezadir/AIMLInterviews) — **Beginner**. Practice AI and machine-learning interview topics through organized preparation material.
601. [kdn251/interviews](https://github.com/kdn251/interviews) — **Intermediate**. Review algorithms, common interview topics, and computing fundamentals.
602. [h5bp/Front-end-Developer-Interview-Questions](https://github.com/h5bp/Front-end-Developer-Interview-Questions) — **Intermediate**. Review web fundamentals and engineering interview prompts.
603. [Awesome-Interview/awesome-interview-questions](https://github.com/Awesome-Interview/awesome-interview-questions) — **Intermediate**. Browse technical interview preparation resources across disciplines.
604. [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability) — **Intermediate**. Study scalability patterns and engineering lessons from production systems.
605. [bregman-arie/devops-exercises](https://github.com/bregman-arie/devops-exercises) — **Intermediate**. Practice infrastructure, cloud, networking, and DevOps interview questions.
606. [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) — **Intermediate**. Deepen system understanding by rebuilding foundational software tools.
607. [dair-ai/ML-YouTube-Courses](https://github.com/dair-ai/ML-YouTube-Courses) — **Intermediate**. Identify course materials for reviewing machine-learning interview foundations.
608. [neetcode-gh/leetcode](https://github.com/neetcode-gh/leetcode) — **Intermediate**. Review interview-style algorithm problems and implementation patterns.
609. [doocs/leetcode](https://github.com/doocs/leetcode) — **Intermediate**. Study algorithm problems through solutions in multiple programming languages.
610. [CyC2018/CS-Notes](https://github.com/CyC2018/CS-Notes) — **Intermediate**. Review computer science topics relevant to technical interviews.
611. [ashishps1/awesome-leetcode-resources](https://github.com/ashishps1/awesome-leetcode-resources) — **Intermediate**. Find organized algorithm practice and coding interview learning resources.
612. [checkcheckzz/system-design-interview](https://github.com/checkcheckzz/system-design-interview) — **Intermediate**. Explore architecture and distributed-system interview considerations.
613. [prasadgujar/low-level-design-primer](https://github.com/prasadgujar/low-level-design-primer) — **Intermediate**. Practice object modeling and low-level design exercises.
614. [ashishps1/awesome-system-design-resources](https://github.com/ashishps1/awesome-system-design-resources) — **Intermediate**. Explore system-design learning and practical architecture examples.
615. [ashishps1/awesome-low-level-design](https://github.com/ashishps1/awesome-low-level-design) — **Intermediate**. Practice object-oriented design and low-level architecture.
616. [khangich/machine-learning-interview](https://github.com/khangich/machine-learning-interview) — **Intermediate**. Review ML interview questions and practical problem framing.
617. [andrewekhalel/MLQuestions](https://github.com/andrewekhalel/MLQuestions) — **Intermediate**. Review questions covering machine-learning core concepts.
618. [alexeygrigorev/data-science-interviews](https://github.com/alexeygrigorev/data-science-interviews) — **Intermediate**. Prepare for technical data-science discussions through example questions.
619. [InterviewReady/system-design-resources](https://github.com/InterviewReady/system-design-resources) — **Intermediate**. Review resources for architectural trade-offs and systems interview practice.
620. [gto76/python-cheatsheet](https://github.com/gto76/python-cheatsheet) — **Intermediate**. Review common Python idioms and standard-library patterns before interviews.
621. [gradio-app/gradio](https://github.com/gradio-app/gradio) — **Intermediate**. Build simple model demos to show in a technical portfolio.
622. [dwyl/learn-tdd](https://github.com/dwyl/learn-tdd) — **Intermediate**. Practice test-driven problem solving and communicate assumptions.
623. [madd86/awesome-system-design](https://github.com/madd86/awesome-system-design) — **Advanced**. Discover reference material for designing complex software systems.
624. [danluu/post-mortems](https://github.com/danluu/post-mortems) — **Advanced**. Learn reliability lessons from documented technology incidents.
625. [alex/what-happens-when](https://github.com/alex/what-happens-when) — **Advanced**. Study the layered networking and systems events triggered by a browser request.
626. [jepsen-io/jepsen](https://github.com/jepsen-io/jepsen) — **Advanced**. Investigate correctness testing for distributed data systems.
627. [a8m/golang-cheat-sheet](https://github.com/a8m/golang-cheat-sheet) — **Advanced**. Review practical Go syntax and engineering language fundamentals.

