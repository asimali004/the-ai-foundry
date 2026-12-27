# AI Engineering: 500 GitHub Resources

**A practical learning roadmap from Python foundations to production AI systems.**

Explore exactly 500 distinct public GitHub repositories, arranged by subject and difficulty. The collection balances courses, reference implementations, frameworks, engineering tools, project examples, and interview preparation. Each entry explains why it is useful, rather than relying on repository names alone.

## How to use this roadmap

1. Start with **Python & Software Foundations** and **Math & Statistics**; build small projects using the tools.
2. Learn **Machine Learning** and **Deep Learning**, using a reproducible training and evaluation workflow.
3. Try **Projects & Courses** alongside **LLM Engineering**, **Retrieval & RAG**, and **Agents**. Progress from a simple baseline to a working application.
4. Study **MCP**, **Evaluation**, **Serving**, **MLOps**, **Data Engineering**, and **Security** before deploying anything with real users or sensitive data.
5. Explore **Multimodal** if your work combines text with image, audio, or documents; use **Interview & System Design** to consolidate your understanding.

Beginner = approachable with basic programming; Intermediate = assumes working programming and AI knowledge; Advanced = systems, specialized research or optimization. These are editorial learning recommendations, not official prerequisites.

The complete machine-readable index is in [resources.csv](resources.csv).

## Contents

- [Python & Software Foundations](#python--software-foundations) (40)
- [Math & Statistics](#math--statistics) (30)
- [Machine Learning](#machine-learning) (35)
- [Deep Learning](#deep-learning) (25)
- [Projects & Courses](#projects--courses) (30)
- [LLM Engineering](#llm-engineering) (35)
- [Retrieval & RAG](#retrieval--rag) (35)
- [Agents](#agents) (35)
- [MCP](#mcp) (25)
- [Evaluation](#evaluation) (30)
- [Serving](#serving) (30)
- [MLOps](#mlops) (30)
- [Data Engineering](#data-engineering) (35)
- [Security](#security) (25)
- [Multimodal](#multimodal) (30)
- [Interview & System Design](#interview--system-design) (30)

## Verification and scope

- Repository links were checked against canonical repository IDs using GitHub’s public REST repository metadata or REST search on 2026-12-27 (UTC); all 500 were public and non-archived at that check.
- Duplicate aliases and renamed repositories were resolved using canonical IDs. No repositories were added merely to match a star count; the list prioritizes practical relevance and learning progression.
- GitHub stars and last-push dates are included in the CSV only where those fields were returned by the public search endpoint; blank values are not zero. A non-archived repository is not necessarily actively maintained, and some older educational references remain useful.
- Inclusion is not a claim that every repository was installed, tested, security-audited, or independently evaluated. Check the current README, dependencies, license, releases, and infrastructure requirements before running code.
- The linked repositories are public, but some examples may reference paid cloud services, model APIs or restricted weights. Read locally or use free resources where possible; do not create accounts or incur charges just to follow the roadmap.
- Repository contents remain under their respective authors’ licenses. Descriptions here are original short editorial guides based on public repository purpose.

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
15. [pola-rs/polars](https://github.com/pola-rs/polars) — **Intermediate**. Learn fast columnar data processing and lazy query execution.
16. [pytest-dev/pytest](https://github.com/pytest-dev/pytest) — **Intermediate**. Write maintainable unit tests and use fixtures to validate Python behavior.
17. [HypothesisWorks/hypothesis](https://github.com/HypothesisWorks/hypothesis) — **Intermediate**. Design property-based tests that explore generated edge cases.
18. [astral-sh/ruff](https://github.com/astral-sh/ruff) — **Intermediate**. Use fast automated formatting and linting to improve Python code quality.
19. [astral-sh/uv](https://github.com/astral-sh/uv) — **Intermediate**. Manage Python dependencies, project environments, and tooling efficiently.
20. [pypa/pip](https://github.com/pypa/pip) — **Intermediate**. Understand package installation and Python dependency management.
21. [pypa/sampleproject](https://github.com/pypa/sampleproject) — **Intermediate**. Study a minimal structure for distributing a Python package.
22. [python/typeshed](https://github.com/python/typeshed) — **Intermediate**. Investigate standardized type annotations for Python libraries.
23. [python/mypy](https://github.com/python/mypy) — **Intermediate**. Catch type-related defects before executing Python programs.
24. [pydantic/pydantic](https://github.com/pydantic/pydantic) — **Intermediate**. Validate structured input and output against typed Python schemas.
25. [fastapi/fastapi](https://github.com/fastapi/fastapi) — **Intermediate**. Build typed web APIs suitable for ML and AI applications.
26. [encode/httpx](https://github.com/encode/httpx) — **Intermediate**. Write synchronous and asynchronous HTTP clients for integrations.
27. [psf/requests](https://github.com/psf/requests) — **Intermediate**. Make HTTP requests and handle API responses in Python.
28. [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) — **Intermediate**. Model relational data and perform database access in Python.
29. [python-poetry/poetry](https://github.com/python-poetry/poetry) — **Intermediate**. Manage Python dependency resolution and package releases.
30. [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) — **Intermediate**. Study an integrated web application stack with an API and database.
31. [docker/compose](https://github.com/docker/compose) — **Intermediate**. Define and run multi-container development environments.
32. [git/git](https://github.com/git/git) — **Intermediate**. Understand the implementation and workflow of distributed source control.
33. [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit) — **Intermediate**. Automate code checks before changes are committed.
34. [tqdm/tqdm](https://github.com/tqdm/tqdm) — **Intermediate**. Add progress indicators to data pipelines and iterative processes.
35. [Textualize/rich](https://github.com/Textualize/rich) — **Intermediate**. Produce readable terminal output, logs, tables, and formatting.
36. [pallets/click](https://github.com/pallets/click) — **Intermediate**. Design command-line interfaces around Python functions.
37. [python-trio/trio](https://github.com/python-trio/trio) — **Advanced**. Study structured concurrency for reliable asynchronous Python services.
38. [python/peps](https://github.com/python/peps) — **Advanced**. Study the proposals and design rationale behind the Python language.
39. [cython/cython](https://github.com/cython/cython) — **Advanced**. Compile Python-like code for performance-critical numerical workloads.
40. [pybind/pybind11](https://github.com/pybind/pybind11) — **Advanced**. Create Python bindings for C++ components and numerical libraries.

## Math & Statistics

Learn probability, linear algebra, optimization, statistics and the reasoning behind model behavior.

41. [dair-ai/Mathematics-for-ML](https://github.com/dair-ai/Mathematics-for-ML) — **Beginner**. Follow a structured collection of mathematical prerequisites for machine learning.
42. [mml-book/mml-book.github.io](https://github.com/mml-book/mml-book.github.io) — **Beginner**. Study linear algebra, calculus, probability, and optimization for machine learning.
43. [ossu/math](https://github.com/ossu/math) — **Beginner**. Build a self-directed mathematical foundation through organized learning materials.
44. [Experience-Monks/math-as-code](https://github.com/Experience-Monks/math-as-code) — **Beginner**. Relate commonly used mathematical notation to practical code expressions.
45. [fastai/numerical-linear-algebra](https://github.com/fastai/numerical-linear-algebra) — **Beginner**. Explore computational linear algebra through numerical notebooks.
46. [pim-book/programmers-introduction-to-mathematics](https://github.com/pim-book/programmers-introduction-to-mathematics) — **Beginner**. Learn mathematical thinking through programming examples.
47. [rossant/awesome-math](https://github.com/rossant/awesome-math) — **Beginner**. Discover educational references across mathematical subfields.
48. [patrickwalls/mathematicalpython](https://github.com/patrickwalls/mathematicalpython) — **Beginner**. Practice mathematical computation and visualization with Python and Jupyter.
49. [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) — **Beginner**. Learn to present numerical and scientific results effectively.
50. [scipy/scipy](https://github.com/scipy/scipy) — **Intermediate**. Use numerical integration, optimization, statistics, and scientific algorithms.
51. [sympy/sympy](https://github.com/sympy/sympy) — **Intermediate**. Perform symbolic algebra, differentiation, and mathematical manipulation.
52. [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels) — **Intermediate**. Fit statistical models and conduct inference and diagnostics.
53. [pymc-devs/pymc](https://github.com/pymc-devs/pymc) — **Intermediate**. Implement Bayesian statistical models and posterior inference.
54. [stan-dev/stan](https://github.com/stan-dev/stan) — **Intermediate**. Study probabilistic modeling and sampling implementations.
55. [pyro-ppl/pyro](https://github.com/pyro-ppl/pyro) — **Intermediate**. Build probabilistic programs with differentiable tensor computations.
56. [pyro-ppl/numpyro](https://github.com/pyro-ppl/numpyro) — **Intermediate**. Develop Bayesian models with JAX-based sampling and inference.
57. [CamDavidsonPilon/Probabilistic-Programming-and-Bayesian-Methods-for-Hackers](https://github.com/CamDavidsonPilon/Probabilistic-Programming-and-Bayesian-Methods-for-Hackers) — **Intermediate**. Work through practical Bayesian inference and probabilistic modeling examples.
58. [neonwatty/machine-learning-refined](https://github.com/neonwatty/machine-learning-refined) — **Intermediate**. Derive machine-learning models from optimization and core mathematics.
59. [tirthajyoti/Stats-Maths-with-Python](https://github.com/tirthajyoti/Stats-Maths-with-Python) — **Intermediate**. Explore statistical, mathematical, and numerical programming practice.
60. [cvxpy/cvxpy](https://github.com/cvxpy/cvxpy) — **Intermediate**. Formulate convex optimization problems using a Python modeling language.
61. [google/or-tools](https://github.com/google/or-tools) — **Intermediate**. Solve routing, scheduling, and other combinatorial optimization problems.
62. [jump-dev/JuMP.jl](https://github.com/jump-dev/JuMP.jl) — **Intermediate**. Express mathematical optimization problems in Julia.
63. [pymc-devs/pytensor](https://github.com/pymc-devs/pytensor) — **Intermediate**. Construct symbolic multidimensional computations for probabilistic models.
64. [jax-ml/jax](https://github.com/jax-ml/jax) — **Intermediate**. Differentiate, compile, and vectorize numerical functions.
65. [tensorflow/probability](https://github.com/tensorflow/probability) — **Intermediate**. Use differentiable probability distributions and statistical modeling components.
66. [scipy/scipy-cookbook](https://github.com/scipy/scipy-cookbook) — **Advanced**. Study applied scientific computation examples and recipes.
67. [google-deepmind/mathematics_dataset](https://github.com/google-deepmind/mathematics_dataset) — **Advanced**. Generate mathematical problem examples for evaluating reasoning systems.
68. [ebrahimpichka/awesome-optimization](https://github.com/ebrahimpichka/awesome-optimization) — **Advanced**. Find advanced learning resources on mathematical optimization methods.
69. [MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) — **Advanced**. Study the mathematical foundations underlying reinforcement learning.
70. [joanbruna/MathsDL-spring18](https://github.com/joanbruna/MathsDL-spring18) — **Advanced**. Investigate theoretical topics in deep learning mathematics.

## Machine Learning

Understand baseline models, feature engineering, evaluation and supervised or unsupervised learning.

71. [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) — **Beginner**. Learn estimator APIs for regression, classification and clustering.
72. [trekhleb/homemade-machine-learning](https://github.com/trekhleb/homemade-machine-learning) — **Beginner**. Explore common ML algorithms through interactive notebooks.
73. [academic/awesome-datascience](https://github.com/academic/awesome-datascience) — **Beginner**. Navigate a broad data-science learning reference.
74. [donnemartin/data-science-ipython-notebooks](https://github.com/donnemartin/data-science-ipython-notebooks) — **Beginner**. Practice statistical and predictive modeling in Python notebooks.
75. [MLEveryday/100-Days-Of-ML-Code](https://github.com/MLEveryday/100-Days-Of-ML-Code) — **Beginner**. Practice ML with Chinese-language learning materials.
76. [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) — **Intermediate**. Study recommendation modeling and evaluation methods.
77. [eriklindernoren/ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) — **Intermediate**. Implement standard ML models with NumPy rather than estimator wrappers.
78. [dmlc/xgboost](https://github.com/dmlc/xgboost) — **Intermediate**. Fit and tune gradient-boosted tree models at scale.
79. [shap/shap](https://github.com/shap/shap) — **Intermediate**. Inspect feature effects using Shapley-based explanations.
80. [lightgbm-org/LightGBM](https://github.com/lightgbm-org/LightGBM) — **Intermediate**. Train efficient gradient-boosted trees on large structured datasets.
81. [catboost/catboost](https://github.com/catboost/catboost) — **Intermediate**. Build boosted decision-tree models that handle categorical inputs.
82. [optuna/optuna](https://github.com/optuna/optuna) — **Intermediate**. Optimize model hyperparameters through programmatic search.
83. [scikit-learn-contrib/imbalanced-learn](https://github.com/scikit-learn-contrib/imbalanced-learn) — **Intermediate**. Experiment with resampling and algorithms for imbalanced labels.
84. [scikit-learn-contrib/metric-learn](https://github.com/scikit-learn-contrib/metric-learn) — **Intermediate**. Learn supervised metrics for similarity-aware modeling.
85. [meta/prophet](https://github.com/meta/prophet) — **Intermediate**. Forecast seasonal time series with explicit trend components.
86. [sktime/sktime](https://github.com/sktime/sktime) — **Intermediate**. Compare time-series estimators within a consistent interface.
87. [unit8co/darts](https://github.com/unit8co/darts) — **Intermediate**. Build and evaluate historical time-series forecasting models.
88. [Nixtla/statsforecast](https://github.com/Nixtla/statsforecast) — **Intermediate**. Scale statistical forecasting across collections of time series.
89. [automl/auto-sklearn](https://github.com/automl/auto-sklearn) — **Intermediate**. Study automated estimator and hyperparameter selection.
90. [autogluon/autogluon](https://github.com/autogluon/autogluon) — **Intermediate**. Train automated models across structured and multimodal datasets.
91. [interpretml/interpret](https://github.com/interpretml/interpret) — **Intermediate**. Explore interpretable prediction models and explanation techniques.
92. [marcotcr/lime](https://github.com/marcotcr/lime) — **Intermediate**. Investigate local model explanations around individual predictions.
93. [scikit-learn-contrib/hdbscan](https://github.com/scikit-learn-contrib/hdbscan) — **Intermediate**. Find density-based clusters of varying shapes.
94. [lmcinnes/umap](https://github.com/lmcinnes/umap) — **Intermediate**. Reduce high-dimensional representations for compact embedding analysis.
95. [sebp/scikit-survival](https://github.com/sebp/scikit-survival) — **Intermediate**. Compare survival-analysis estimators and time-to-event performance.
96. [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines) — **Intermediate**. Fit interpretable statistical models for time-to-event data.
97. [pytorch-tabular/pytorch_tabular](https://github.com/pytorch-tabular/pytorch_tabular) — **Intermediate**. Train deep-learning models on structured feature tables.
98. [mljar/mljar-supervised](https://github.com/mljar/mljar-supervised) — **Intermediate**. Benchmark automated supervised learning on tabular datasets.
99. [scikit-multilearn/scikit-multilearn](https://github.com/scikit-multilearn/scikit-multilearn) — **Intermediate**. Model problems that assign multiple labels per observation.
100. [online-ml/river](https://github.com/online-ml/river) — **Intermediate**. Update predictive models incrementally from data streams.
101. [lutzroeder/netron](https://github.com/lutzroeder/netron) — **Intermediate**. Inspect the architecture and tensors of trained models.
102. [lukasmasuch/best-of-ml-python](https://github.com/lukasmasuch/best-of-ml-python) — **Intermediate**. Discover Python ML libraries through a ranked reference.
103. [explosion/spaCy](https://github.com/explosion/spaCy) — **Intermediate**. Build tokenization, tagging and other NLP processing pipelines.
104. [sebastianruder/NLP-progress](https://github.com/sebastianruder/NLP-progress) — **Intermediate**. Compare NLP research tasks, datasets and historical progress.
105. [google-research/google-research](https://github.com/google-research/google-research) — **Advanced**. Read research implementation code for diverse experimental methods.

## Deep Learning

Build neural networks, then study training frameworks and model architectures.

106. [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en) — **Beginner**. Learn deep learning from an interactive textbook with code exercises.
107. [fastai/fastbook](https://github.com/fastai/fastbook) — **Beginner**. Read fast.ai's notebook-form textbook and run examples.
108. [mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning) — **Beginner**. Practice PyTorch through structured beginner exercises.
109. [keras-team/keras](https://github.com/keras-team/keras) — **Beginner**. Prototype common neural architectures through Keras APIs.
110. [aymericdamien/TensorFlow-Examples](https://github.com/aymericdamien/TensorFlow-Examples) — **Beginner**. Experiment with introductory TensorFlow examples.
111. [yunjey/pytorch-tutorial](https://github.com/yunjey/pytorch-tutorial) — **Beginner**. Practice core neural-network patterns with PyTorch examples.
112. [ujjwalkarn/Machine-Learning-Tutorials](https://github.com/ujjwalkarn/Machine-Learning-Tutorials) — **Beginner**. Review selected ML and DL tutorials and introductory resources.
113. [dair-ai/ml-visuals](https://github.com/dair-ai/ml-visuals) — **Beginner**. Use customizable neural-network illustrations in study notes.
114. [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) — **Intermediate**. Implement neural models using TensorFlow.
115. [pytorch/pytorch](https://github.com/pytorch/pytorch) — **Intermediate**. Build differentiable tensor programs and train dynamic neural networks.
116. [Lightning-AI/pytorch-lightning](https://github.com/Lightning-AI/pytorch-lightning) — **Intermediate**. Organize model training loops using Lightning.
117. [fastai/fastai](https://github.com/fastai/fastai) — **Intermediate**. Train neural models with high-level fastai abstractions.
118. [WZMIAOMIAO/deep-learning-for-image-processing](https://github.com/WZMIAOMIAO/deep-learning-for-image-processing) — **Intermediate**. Practice visual classification and detection neural architectures.
119. [terryum/awesome-deep-learning-papers](https://github.com/terryum/awesome-deep-learning-papers) — **Intermediate**. Find influential deep-learning papers for foundational reading.
120. [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) — **Intermediate**. Build image-translation models using paired and unpaired training data.
121. [pyg-team/pytorch_geometric](https://github.com/pyg-team/pytorch_geometric) — **Intermediate**. Learn graph neural networks and message-passing layers.
122. [PaddlePaddle/Paddle](https://github.com/PaddlePaddle/Paddle) — **Intermediate**. Develop scalable neural models using PaddlePaddle.
123. [nndl/nndl](https://github.com/nndl/nndl) — **Intermediate**. Study neural-network theory with Chinese-language course materials.
124. [tensorflow/tfjs](https://github.com/tensorflow/tfjs) — **Intermediate**. Train and deploy neural models in JavaScript.
125. [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) — **Intermediate**. Experiment with reinforcement-learning agents in simulations.
126. [floodsung/Deep-Learning-Papers-Reading-Roadmap](https://github.com/floodsung/Deep-Learning-Papers-Reading-Roadmap) — **Intermediate**. Choose important deep-learning papers in a learning sequence.
127. [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) — **Advanced**. Trace modern deep learning papers alongside annotated implementations.
128. [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) — **Advanced**. Study distributed large-model training and memory-saving techniques.
129. [hpcaitech/ColossalAI](https://github.com/hpcaitech/ColossalAI) — **Advanced**. Explore parallelization and efficient training for large neural models.
130. [Tencent/ncnn](https://github.com/Tencent/ncnn) — **Advanced**. Deploy optimized neural models to mobile devices.

## Projects & Courses

Practice applied AI development through worked examples, tutorials and end-to-end builds.

131. [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) — **Beginner**. Work through introductory ML lessons and exercises.
132. [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) — **Beginner**. Work through AI engineering fundamentals and project-oriented practice.
133. [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) — **Beginner**. Follow a multi-lesson generative AI application course.
134. [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) — **Beginner**. Learn agent concepts and implementation from introductory lessons.
135. [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) — **Beginner**. Build neural networks and language models through educational notebooks.
136. [karpathy/micrograd](https://github.com/karpathy/micrograd) — **Beginner**. Understand backpropagation through a tiny autodiff engine.
137. [huggingface/course](https://github.com/huggingface/course) — **Beginner**. Learn Transformer libraries through the Hugging Face course.
138. [huggingface/agents-course](https://github.com/huggingface/agents-course) — **Beginner**. Build tool-enabled agents through a structured course.
139. [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) — **Intermediate**. Learn core AI techniques with guided examples.
140. [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) — **Intermediate**. Train a small GPT architecture in a compact project.
141. [karpathy/nanochat](https://github.com/karpathy/nanochat) — **Intermediate**. Study a compact end-to-end language model development stack.
142. [huggingface/cookbook](https://github.com/huggingface/cookbook) — **Intermediate**. Follow example recipes for real-world model workflows.
143. [openai/openai-cookbook](https://github.com/openai/openai-cookbook) — **Intermediate**. Explore practical examples for model-based applications.
144. [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) — **Intermediate**. Study practical patterns for context, tools and model use.
145. [google-gemini/cookbook](https://github.com/google-gemini/cookbook) — **Intermediate**. Follow worked examples for multimodal model use.
146. [DataTalksClub/machine-learning-zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) — **Intermediate**. Build and deploy classical ML projects with a structured curriculum.
147. [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) — **Intermediate**. Build hands-on retrieval-augmented applications from a free course.
148. [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) — **Intermediate**. Study prompts, tools and context engineering with examples.
149. [karpathy/char-rnn](https://github.com/karpathy/char-rnn) — **Intermediate**. Study an early character-level recurrent model implementation.
150. [karpathy/makemore](https://github.com/karpathy/makemore) — **Intermediate**. Implement language modeling fundamentals through progressively richer examples.
151. [eugeneyan/applied-ml](https://github.com/eugeneyan/applied-ml) — **Intermediate**. Review technical case studies on applied ML.
152. [NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) — **Intermediate**. Practice prompt-engineering patterns using notebooks.
153. [NirDiamant/agents-towards-production](https://github.com/NirDiamant/agents-towards-production) — **Intermediate**. Develop agent workflows from prototype toward production.
154. [daveebbelaar/ai-cookbook](https://github.com/daveebbelaar/ai-cookbook) — **Intermediate**. Run practical AI engineering example projects.
155. [google/adk-recipes](https://github.com/google/adk-recipes) — **Intermediate**. Learn agent patterns from worked development recipes.
156. [google/gemma.cpp](https://github.com/google/gemma.cpp) — **Intermediate**. Experiment with efficient local Gemma inference.
157. [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) — **Advanced**. Study simulated team workflows for AI-assisted development.
158. [deepspeedai/DeepSpeedExamples](https://github.com/deepspeedai/DeepSpeedExamples) — **Advanced**. Explore scalable DeepSpeed training and inference example projects.
159. [meta-llama/llama-cookbook](https://github.com/meta-llama/llama-cookbook) — **Advanced**. Study fine-tuning, inference and integration recipes.
160. [huggingface/alignment-handbook](https://github.com/huggingface/alignment-handbook) — **Advanced**. Study instruction tuning and alignment training recipes.

## LLM Engineering

Understand language-model architecture, tokenization, adaptation and request handling.

161. [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) — **Beginner**. Implement a GPT-like architecture layer by layer in PyTorch.
162. [mlabonne/llm-course](https://github.com/mlabonne/llm-course) — **Beginner**. Follow a practical LLM curriculum with notebook exercises.
163. [ollama/ollama](https://github.com/ollama/ollama) — **Beginner**. Run local language models and experiment with chat APIs.
164. [f/prompts.chat](https://github.com/f/prompts.chat) — **Beginner**. Explore reusable prompt patterns and write your own variations.
165. [open-webui/open-webui](https://github.com/open-webui/open-webui) — **Beginner**. Explore self-hosted interfaces for local and external model endpoints.
166. [janhq/jan](https://github.com/janhq/jan) — **Beginner**. Explore offline desktop access to language models.
167. [unslothai/unsloth](https://github.com/unslothai/unsloth) — **Intermediate**. Experiment with efficient local language-model training and inference.
168. [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) — **Intermediate**. Fine-tune and adapt diverse language and vision-language models.
169. [huggingface/transformers](https://github.com/huggingface/transformers) — **Intermediate**. Load, adapt and run pretrained Transformer architectures.
170. [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) — **Intermediate**. Optimize model-driven pipelines from declarative components.
171. [huggingface/trl](https://github.com/huggingface/trl) — **Intermediate**. Study post-training and reinforcement-learning workflows for Transformers.
172. [huggingface/peft](https://github.com/huggingface/peft) — **Intermediate**. Adapt larger neural models using parameter-efficient techniques.
173. [QwenLM/Qwen](https://github.com/QwenLM/Qwen) — **Intermediate**. Study the original model series and reference inference examples.
174. [openai/tiktoken](https://github.com/openai/tiktoken) — **Intermediate**. Estimate token usage with a compatible tokenizer.
175. [google/sentencepiece](https://github.com/google/sentencepiece) — **Intermediate**. Train language-independent subword models.
176. [guidance-ai/guidance](https://github.com/guidance-ai/guidance) — **Intermediate**. Constrain and control model generation using structured templates.
177. [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) — **Intermediate**. Generate structured model outputs with token-level constraints.
178. [567-labs/instructor](https://github.com/567-labs/instructor) — **Intermediate**. Validate extracted model output using typed schemas.
179. [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua) — **Intermediate**. Explore prompt compression under context constraints.
180. [karpathy/llm.c](https://github.com/karpathy/llm.c) — **Intermediate**. Study a low-level reference implementation of language model training.
181. [allenai/OLMo](https://github.com/allenai/OLMo) — **Intermediate**. Study open language-model training and inference artifacts.
182. [allenai/open-instruct](https://github.com/allenai/open-instruct) — **Intermediate**. Explore post-training datasets and recipes.
183. [BerriAI/litellm](https://github.com/BerriAI/litellm) — **Intermediate**. Route model requests through a unified gateway.
184. [mudler/LocalAI](https://github.com/mudler/LocalAI) — **Intermediate**. Serve language, vision and audio models through a common local engine.
185. [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) — **Intermediate**. Study a multi-provider self-hosted chat implementation.
186. [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) — **Intermediate**. Compare model resource requirements against local hardware.
187. [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) — **Advanced**. Configure model fine-tuning workflows and training datasets.
188. [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) — **Advanced**. Explore use and evaluation patterns for an open language model family.
189. [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) — **Advanced**. Study mixture-of-experts model architecture and inference implementation.
190. [deepseek-ai/DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) — **Advanced**. Explore open reasoning model evaluation and distillation materials.
191. [huggingface/tokenizers](https://github.com/huggingface/tokenizers) — **Advanced**. Train and inspect efficient subword tokenization algorithms.
192. [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) — **Advanced**. Study large-scale transformer training and parallelism.
193. [EleutherAI/gpt-neox](https://github.com/EleutherAI/gpt-neox) — **Advanced**. Inspect distributed autoregressive language model training.
194. [google-research/t5x](https://github.com/google-research/t5x) — **Advanced**. Study scalable text-to-text model training.
195. [huggingface/nanotron](https://github.com/huggingface/nanotron) — **Advanced**. Explore distributed transformer training from lightweight components.

## Retrieval & RAG

Build document ingestion, vector search, retrieval, ranking and grounded question answering.

196. [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub) — **Beginner**. Build practical retrieval systems through guided tutorials.
197. [datawhalechina/all-in-rag](https://github.com/datawhalechina/all-in-rag) — **Beginner**. Follow a Chinese-language full-stack RAG tutorial.
198. [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) — **Intermediate**. Experiment with retrieval augmentation techniques in guided notebooks.
199. [run-llama/llama_index](https://github.com/run-llama/llama_index) — **Intermediate**. Learn document-processing primitives for model-backed applications.
200. [milvus-io/milvus](https://github.com/milvus-io/milvus) — **Intermediate**. Index high-dimensional embedding vectors at scale.
201. [deepset-ai/haystack](https://github.com/deepset-ai/haystack) — **Intermediate**. Combine retrievers, generators and document stores in composable pipelines.
202. [chroma-core/chroma](https://github.com/chroma-core/chroma) — **Intermediate**. Use a purpose-built semantic search store for agent memory.
203. [facebookresearch/faiss](https://github.com/facebookresearch/faiss) — **Intermediate**. Compare nearest-neighbor search and vector indexing algorithms.
204. [qdrant/qdrant](https://github.com/qdrant/qdrant) — **Intermediate**. Build vector similarity search services with metadata filtering.
205. [weaviate/weaviate](https://github.com/weaviate/weaviate) — **Intermediate**. Experiment with hybrid retrieval and vector-aware storage.
206. [pgvector/pgvector](https://github.com/pgvector/pgvector) — **Intermediate**. Add embedding similarity search to PostgreSQL.
207. [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) — **Intermediate**. Generate sentence embeddings and neural reranking scores.
208. [FlagOpen/FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) — **Intermediate**. Study embedding and reranker training and inference.
209. [stanford-futuredata/ColBERT](https://github.com/stanford-futuredata/ColBERT) — **Intermediate**. Experiment with late-interaction retrieval architectures.
210. [elastic/elasticsearch](https://github.com/elastic/elasticsearch) — **Intermediate**. Build and tune distributed text and hybrid search services.
211. [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) — **Intermediate**. Serve full-text and vector search workloads.
212. [apache/lucene](https://github.com/apache/lucene) — **Intermediate**. Study information retrieval indexes and scoring implementations.
213. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) — **Intermediate**. Build searchable graphs from code and supporting documents.
214. [infiniflow/ragflow](https://github.com/infiniflow/ragflow) — **Intermediate**. Combine ingestion, retrieval, and model context in an integrated engine.
215. [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) — **Intermediate**. Explore efficient graph-assisted retrieval patterns.
216. [ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai) — **Intermediate**. Extract structured data from the web using model-assisted scraping.
217. [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) — **Intermediate**. Parse PDF layout for downstream AI ingestion.
218. [labring/FastGPT](https://github.com/labring/FastGPT) — **Intermediate**. Prototype knowledge-driven LLM workflows.
219. [Cinnamon/kotaemon](https://github.com/Cinnamon/kotaemon) — **Intermediate**. Study an end-user document chat application and its retrieval stack.
220. [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) — **Intermediate**. Investigate controlled assistants over structured enterprise data.
221. [Canner/WrenAI](https://github.com/Canner/WrenAI) — **Intermediate**. Ground generated SQL in governed semantic context.
222. [arc53/DocsGPT](https://github.com/arc53/DocsGPT) — **Intermediate**. Build enterprise document search and question-answering workflows.
223. [neuml/txtai](https://github.com/neuml/txtai) — **Intermediate**. Build semantic search and language workflows.
224. [xberg-io/xberg](https://github.com/xberg-io/xberg) — **Intermediate**. Extract text and tabular content across document formats.
225. [microsoft/graphrag](https://github.com/microsoft/graphrag) — **Advanced**. Use graph construction and summaries for global document reasoning.
226. [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) — **Advanced**. Experiment with structure-aware retrieval without vector indexing.
227. [The-Vibe-Company/quivr](https://github.com/The-Vibe-Company/quivr) — **Advanced**. Ingest continuously changing content with hybrid retrieval.
228. [getzep/graphiti](https://github.com/getzep/graphiti) — **Advanced**. Maintain time-aware knowledge graphs for model context.
229. [cocoindex-io/cocoindex](https://github.com/cocoindex-io/cocoindex) — **Advanced**. Maintain incremental indexing in evolving agent contexts.
230. [Future-House/paper-qa](https://github.com/Future-House/paper-qa) — **Advanced**. Answer questions grounded in scientific documents with citations.

## Agents

Implement tool use, workflows, state, memory, coordination and human review.

231. [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) — **Beginner**. Follow tutorials from simple conversational bots to multi-agent workflows.
232. [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) — **Beginner**. Experiment with a terminal-based coding agent.
233. [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) — **Beginner**. Find examples of potential agent use cases across industries.
234. [walkinglabs/learn-harness-engineering](https://github.com/walkinglabs/learn-harness-engineering) — **Beginner**. Learn harness engineering through practical introductory material.
235. [agno-agi/agno](https://github.com/agno-agi/agno) — **Intermediate**. Implement agents with state, tools and deployment integrations.
236. [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — **Intermediate**. Implement explicit agent state and transition graphs.
237. [langchain-ai/langchain](https://github.com/langchain-ai/langchain) — **Intermediate**. Compose tools, prompts and agent workflows.
238. [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — **Intermediate**. Coordinate specialist agents with explicit roles.
239. [huggingface/smolagents](https://github.com/huggingface/smolagents) — **Intermediate**. Experiment with compact agents that combine code execution and model tools.
240. [openai/openai-agents-python](https://github.com/openai/openai-agents-python) — **Intermediate**. Develop Python-based agents with tools and tracing.
241. [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) — **Intermediate**. Explore integration patterns for agent workflows in Python.
242. [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) — **Intermediate**. Combine model requests, tools, and plugins in application code.
243. [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) — **Intermediate**. Build type-checked model applications with structured data.
244. [microsoft/agent-framework](https://github.com/microsoft/agent-framework) — **Intermediate**. Build model-driven agents and coordinate multi-step workflows.
245. [google/adk-python](https://github.com/google/adk-python) — **Intermediate**. Build tool-using and multi-agent Python applications.
246. [microsoft/agent-lightning](https://github.com/microsoft/agent-lightning) — **Intermediate**. Explore optimization and training of agent behavior.
247. [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) — **Intermediate**. Build multi-step agents with planning and execution primitives.
248. [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — **Intermediate**. Inspect automated workflows composed of AI assistants.
249. [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) — **Intermediate**. Study role-separated programming agents.
250. [mem0ai/mem0](https://github.com/mem0ai/mem0) — **Intermediate**. Persist relevant user and application context across agent sessions.
251. [langchain4j/langchain4j](https://github.com/langchain4j/langchain4j) — **Intermediate**. Develop JVM-based LLM applications with retrieval capabilities.
252. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — **Intermediate**. Study extensible personal-assistant workflows and persistence.
253. [garrytan/gstack](https://github.com/garrytan/gstack) — **Intermediate**. Practice reviewed agent-assisted engineering workflows.
254. [aaif-goose/goose](https://github.com/aaif-goose/goose) — **Intermediate**. Build and run an extensible coding assistant.
255. [wshobson/agents](https://github.com/wshobson/agents) — **Intermediate**. Explore reusable developer-agent plugin patterns.
256. [agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw) — **Intermediate**. Explore self-hosted personal assistants for communication channels.
257. [ComposioHQ/composio](https://github.com/ComposioHQ/composio) — **Intermediate**. Connect agent tool calls to application integrations.
258. [kestra-io/kestra](https://github.com/kestra-io/kestra) — **Intermediate**. Coordinate durable general-purpose automated workflows.
259. [activepieces/activepieces](https://github.com/activepieces/activepieces) — **Intermediate**. Build visually configured tool-using workflow automations.
260. [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) — **Intermediate**. Build observable tool-using agents with a structured framework.
261. [letta-ai/letta](https://github.com/letta-ai/letta) — **Advanced**. Experiment with stateful assistants that retain long-term context.
262. [bytedance/deer-flow](https://github.com/bytedance/deer-flow) — **Advanced**. Study execution harnesses for long-running agent projects.
263. [topoteretes/cognee](https://github.com/topoteretes/cognee) — **Advanced**. Structure agent memory using graph-based retrieval.
264. [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw) — **Advanced**. Understand isolated self-hosted assistant containers.
265. [dapr/dapr](https://github.com/dapr/dapr) — **Advanced**. Compose portable workflow and state-processing services.

## MCP

Learn the Model Context Protocol, inspect integrations and build compatible tools.

266. [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) — **Beginner**. Implement MCP clients and servers using the official Python SDK.
267. [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) — **Beginner**. Learn MCP through official reference server implementations.
268. [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) — **Beginner**. Implement protocol-compatible tools and clients in TypeScript.
269. [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) — **Beginner**. Debug protocol capabilities, resources and tool requests interactively.
270. [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) — **Beginner**. Study the official protocol specification and concepts.
271. [microsoft/mcp-for-beginners](https://github.com/microsoft/mcp-for-beginners) — **Beginner**. Follow introductory protocol examples and lessons.
272. [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — **Beginner**. Discover existing Model Context Protocol server examples.
273. [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — **Beginner**. Explore officially maintained Claude Code plugin examples.
274. [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) — **Intermediate**. Build MCP clients and servers using Python abstractions.
275. [upstash/context7](https://github.com/upstash/context7) — **Intermediate**. Provide current library documentation as model context.
276. [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — **Intermediate**. Connect coding assistants to browser debugging tools.
277. [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) — **Intermediate**. Connect browser-control tools through Microsoft's Playwright server.
278. [github/github-mcp-server](https://github.com/github/github-mcp-server) — **Intermediate**. Integrate GitHub workflows using its official MCP server.
279. [modelcontextprotocol/java-sdk](https://github.com/modelcontextprotocol/java-sdk) — **Intermediate**. Build MCP integrations in JVM applications.
280. [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) — **Intermediate**. Create protocol-native integrations in .NET.
281. [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk) — **Intermediate**. Implement concurrent MCP integrations in Go.
282. [modelcontextprotocol/rust-sdk](https://github.com/modelcontextprotocol/rust-sdk) — **Intermediate**. Build strongly typed Rust protocol integrations.
283. [modelcontextprotocol/kotlin-sdk](https://github.com/modelcontextprotocol/kotlin-sdk) — **Intermediate**. Develop protocol tools and clients on Kotlin.
284. [modelcontextprotocol/swift-sdk](https://github.com/modelcontextprotocol/swift-sdk) — **Intermediate**. Implement MCP integrations using Swift.
285. [modelcontextprotocol/php-sdk](https://github.com/modelcontextprotocol/php-sdk) — **Intermediate**. Build MCP-compatible tool services in PHP.
286. [mark3labs/mcp-go](https://github.com/mark3labs/mcp-go) — **Intermediate**. Develop protocol-native integrations in Go.
287. [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) — **Intermediate**. Experiment with application connections to protocol servers.
288. [n8n-io/n8n](https://github.com/n8n-io/n8n) — **Intermediate**. Build visual automations with executable code blocks and integrations.
289. [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) — **Intermediate**. Index local implementation context in a persistent code graph.
290. [mksglu/context-mode](https://github.com/mksglu/context-mode) — **Advanced**. Experiment with sandboxed indexing of agent tool output.

## Evaluation

Measure output quality, model behavior, inference performance and production application telemetry.

291. [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) — **Intermediate**. Run repeatable comparisons across model configurations and prompts.
292. [confident-ai/deepeval](https://github.com/confident-ai/deepeval) — **Intermediate**. Define automated tests for application-level model outputs.
293. [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) — **Intermediate**. Measure grounding and retrieval-system behavior.
294. [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) — **Intermediate**. Compare language models over established benchmark tasks.
295. [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) — **Intermediate**. Test LLM-backed agents and identify performance regressions.
296. [evidentlyai/evidently](https://github.com/evidentlyai/evidently) — **Intermediate**. Monitor input distributions and evaluate model outputs over time.
297. [deepchecks/deepchecks](https://github.com/deepchecks/deepchecks) — **Intermediate**. Check model and data quality across development and deployment.
298. [langfuse/langfuse](https://github.com/langfuse/langfuse) — **Intermediate**. Trace model requests and inspect prompt and evaluation results.
299. [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) — **Intermediate**. Link tracing to model output and retrieval evaluation.
300. [truera/trulens](https://github.com/truera/trulens) — **Intermediate**. Measure model application quality with configurable feedback functions.
301. [huggingface/evaluate](https://github.com/huggingface/evaluate) — **Intermediate**. Reuse task-specific metrics and evaluation utilities.
302. [braintrustdata/braintrust-sdk-javascript](https://github.com/braintrustdata/braintrust-sdk-javascript) — **Intermediate**. Integrate model-app traces and experiment comparisons into JavaScript projects.
303. [openlit/openlit](https://github.com/openlit/openlit) — **Intermediate**. Instrument model applications with telemetry and resource metrics.
304. [AgentOps-AI/agentops](https://github.com/AgentOps-AI/agentops) — **Intermediate**. Track agent execution traces for debugging and comparison.
305. [langchain-ai/openevals](https://github.com/langchain-ai/openevals) — **Intermediate**. Evaluate model-application outputs with reusable evaluator components.
306. [openai/evals](https://github.com/openai/evals) — **Advanced**. Define benchmark datasets and reusable model evaluation tasks.
307. [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — **Advanced**. Run controlled evaluations using configurable task and scoring components.
308. [stanford-crfm/helm](https://github.com/stanford-crfm/helm) — **Advanced**. Compare models under a standardized multi-metric evaluation scheme.
309. [huggingface/lighteval](https://github.com/huggingface/lighteval) — **Advanced**. Evaluate language models with configurable task sets.
310. [lm-sys/FastChat](https://github.com/lm-sys/FastChat) — **Advanced**. Study model comparison tooling and conversation serving.
311. [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) — **Advanced**. Evaluate software engineering agents on real repository issues.
312. [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) — **Advanced**. Study an agent for resolving software-engineering tasks.
313. [openai/simple-evals](https://github.com/openai/simple-evals) — **Advanced**. Inspect compact evaluation implementations for language models.
314. [mlcommons/inference](https://github.com/mlcommons/inference) — **Advanced**. Study standardized ML inference performance benchmarks.
315. [mlcommons/training](https://github.com/mlcommons/training) — **Advanced**. Inspect standardized training-performance workloads.
316. [microsoft/promptflow](https://github.com/microsoft/promptflow) — **Advanced**. Prototype, trace and compare language-model application flows.
317. [hendrycks/test](https://github.com/hendrycks/test) — **Advanced**. Inspect a benchmark spanning academic subject knowledge.
318. [Arena-OSS/arena-hard-auto](https://github.com/Arena-OSS/arena-hard-auto) — **Advanced**. Compare instruction-following models on challenging prompts.
319. [tatsu-lab/alpaca_eval](https://github.com/tatsu-lab/alpaca_eval) — **Advanced**. Study automated comparisons of instruction-following model outputs.
320. [huggingface/open-r1](https://github.com/huggingface/open-r1) — **Advanced**. Study reproducible reasoning model training and evaluation experiments.

## Serving

Package and optimize model inference across hardware and deployment environments.

321. [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm) — **Intermediate**. Compile model inference for different hardware platforms.
322. [mlc-ai/web-llm](https://github.com/mlc-ai/web-llm) — **Intermediate**. Run language-model inference in a compatible browser.
323. [huggingface/optimum](https://github.com/huggingface/optimum) — **Intermediate**. Export and optimize transformer models for compatible runtimes.
324. [ml-explore/mlx-examples](https://github.com/ml-explore/mlx-examples) — **Intermediate**. Study practical machine-learning examples on Apple Silicon.
325. [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) — **Intermediate**. Load, adapt and run language models on supported Apple devices.
326. [ggml-org/ggml](https://github.com/ggml-org/ggml) — **Intermediate**. Study tensor kernels and quantized local model execution.
327. [safetensors/safetensors](https://github.com/safetensors/safetensors) — **Intermediate**. Learn safe tensor serialization and efficient checkpoint access.
328. [huggingface/accelerate](https://github.com/huggingface/accelerate) — **Intermediate**. Coordinate distributed training and mixed-precision execution.
329. [bitsandbytes-foundation/bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) — **Intermediate**. Explore low-precision model weights and optimizer states.
330. [kserve/kserve](https://github.com/kserve/kserve) — **Intermediate**. Deploy models with scalable service abstraction on Kubernetes.
331. [SeldonIO/MLServer](https://github.com/SeldonIO/MLServer) — **Intermediate**. Serve ML models with standardized inference interfaces.
332. [ray-project/ray](https://github.com/ray-project/ray) — **Intermediate**. Run distributed application and model workloads.
333. [NVIDIA/Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer) — **Intermediate**. Explore quantization and compression for large model inference.
334. [gpustack/gpustack](https://github.com/gpustack/gpustack) — **Intermediate**. Manage inference deployments across available compute hosts.
335. [lmstudio-ai/lmstudio-js](https://github.com/lmstudio-ai/lmstudio-js) — **Intermediate**. Integrate locally hosted models into JavaScript applications.
336. [vllm-project/vllm](https://github.com/vllm-project/vllm) — **Advanced**. Optimize batched model serving and GPU memory usage.
337. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) — **Advanced**. Run quantized transformer inference using portable C++ runtimes.
338. [sgl-project/sglang](https://github.com/sgl-project/sglang) — **Advanced**. Optimize batched generation and structured language-model programs.
339. [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — **Advanced**. Compile and optimize language-model inference for supported GPUs.
340. [triton-inference-server/server](https://github.com/triton-inference-server/server) — **Advanced**. Host concurrent inference workloads across different model backends.
341. [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime) — **Advanced**. Execute interoperable neural models on diverse hardware.
342. [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) — **Advanced**. Accelerate inference through model optimization and hardware-specific execution.
343. [apache/tvm](https://github.com/apache/tvm) — **Advanced**. Learn model compilation and accelerator-specific operator optimization.
344. [NVIDIA/TensorRT](https://github.com/NVIDIA/TensorRT) — **Advanced**. Optimize neural network execution for NVIDIA hardware.
345. [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) — **Advanced**. Inspect GPU matrix multiplication and neural network kernel templates.
346. [triton-lang/triton](https://github.com/triton-lang/triton) — **Advanced**. Write efficient custom GPU kernels for deep-learning operations.
347. [pytorch/executorch](https://github.com/pytorch/executorch) — **Advanced**. Deploy PyTorch models to resource-constrained environments.
348. [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) — **Advanced**. Study memory-efficient attention kernel implementations.
349. [vllm-project/production-stack](https://github.com/vllm-project/production-stack) — **Advanced**. Study infrastructure for scalable vLLM deployments.
350. [deepspeedai/DeepSpeed-MII](https://github.com/deepspeedai/DeepSpeed-MII) — **Advanced**. Study model serving and inference optimization built on DeepSpeed.

## MLOps

Create traceable training pipelines, experiment tracking, deployments and operational monitoring.

351. [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) — **Beginner**. Follow a practical course on operating ML systems.
352. [pycaret/pycaret](https://github.com/pycaret/pycaret) — **Beginner**. Prototype supervised models using automated ML tools.
353. [GokuMohandas/Made-With-ML](https://github.com/GokuMohandas/Made-With-ML) — **Intermediate**. Study production ML development, testing and deployment.
354. [mlflow/mlflow](https://github.com/mlflow/mlflow) — **Intermediate**. Track experiments, artifacts and model registry records.
355. [wandb/wandb](https://github.com/wandb/wandb) — **Intermediate**. Track training experiments and monitor model development.
356. [bentoml/BentoML](https://github.com/bentoml/BentoML) — **Intermediate**. Package model services and asynchronous inference jobs.
357. [feast-dev/feast](https://github.com/feast-dev/feast) — **Intermediate**. Create reusable online and offline model features.
358. [clearml/clearml](https://github.com/clearml/clearml) — **Intermediate**. Track training experiments and orchestrate model pipelines.
359. [HumanSignal/label-studio](https://github.com/HumanSignal/label-studio) — **Intermediate**. Manage multimodal annotation tasks with standardized output.
360. [EthicalML/awesome-production-machine-learning](https://github.com/EthicalML/awesome-production-machine-learning) — **Intermediate**. Navigate a reference list of tools for production ML.
361. [Avaiga/taipy](https://github.com/Avaiga/taipy) — **Intermediate**. Create production-oriented dashboards around data algorithms.
362. [dagster-io/dagster](https://github.com/dagster-io/dagster) — **Intermediate**. Orchestrate data assets and monitor materialization.
363. [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) — **Intermediate**. Expose open language models through compatible service APIs.
364. [fivetran/great_expectations](https://github.com/fivetran/great_expectations) — **Intermediate**. Validate data expectations as part of pipelines.
365. [aws/amazon-sagemaker-examples](https://github.com/aws/amazon-sagemaker-examples) — **Intermediate**. Explore example workflows for a managed ML platform.
366. [chiphuyen/machine-learning-systems-design](https://github.com/chiphuyen/machine-learning-systems-design) — **Intermediate**. Practice ML systems design decisions with exercises.
367. [Netflix/metaflow](https://github.com/Netflix/metaflow) — **Intermediate**. Manage data science workflows and production deployments.
368. [aimhubio/aim](https://github.com/aimhubio/aim) — **Intermediate**. Inspect experiment metrics and compare model training runs.
369. [zenml-io/zenml](https://github.com/zenml-io/zenml) — **Intermediate**. Build reproducible AI pipelines using portable orchestration.
370. [PacktPublishing/LLM-Engineers-Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) — **Intermediate**. Study end-to-end LLM application development examples.
371. [ashleve/lightning-hydra-template](https://github.com/ashleve/lightning-hydra-template) — **Intermediate**. Set up reproducible PyTorch training experiments.
372. [argilla-io/argilla](https://github.com/argilla-io/argilla) — **Intermediate**. Collaborate on high-quality dataset construction and review.
373. [SwanHubX/SwanLab](https://github.com/SwanHubX/SwanLab) — **Intermediate**. Visualize training metrics and track AI experiments.
374. [itsdecodingai/llm-twin-course](https://github.com/itsdecodingai/llm-twin-course) — **Intermediate**. Build a production-oriented LLM system with retrieval and LLMOps patterns.
375. [stas00/ml-engineering](https://github.com/stas00/ml-engineering) — **Advanced**. Study practical training and engineering concerns in a technical open book.
376. [harvard-edge/cs249r_book](https://github.com/harvard-edge/cs249r_book) — **Advanced**. Study scalable ML systems and emerging workloads.
377. [argoproj/argo-workflows](https://github.com/argoproj/argo-workflows) — **Advanced**. Schedule containerized DAG workflows on Kubernetes.
378. [skypilot-org/skypilot](https://github.com/skypilot-org/skypilot) — **Advanced**. Coordinate ML compute workloads across infrastructure.
379. [flyteorg/flyte](https://github.com/flyteorg/flyte) — **Advanced**. Orchestrate distributed typed ML workflows in Python.
380. [SeldonIO/seldon-core](https://github.com/SeldonIO/seldon-core) — **Advanced**. Manage inference deployment and model monitoring on Kubernetes.

## Data Engineering

Ingest, transform, version and validate datasets and production data streams.

381. [DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) — **Beginner**. Complete a course on building production-style data pipelines.
382. [DataExpert-io/data-engineer-handbook](https://github.com/DataExpert-io/data-engineer-handbook) — **Beginner**. Use a learning reference for core data engineering topics.
383. [andkret/Cookbook](https://github.com/andkret/Cookbook) — **Beginner**. Study a reference guide to data engineering concepts.
384. [Data-Centric-AI-Community/fg-data-profiling](https://github.com/Data-Centric-AI-Community/fg-data-profiling) — **Beginner**. Generate quick descriptive profiles for data quality exploration.
385. [apache/airflow](https://github.com/apache/airflow) — **Intermediate**. Schedule repeatable data and ML workflows.
386. [airbytehq/airbyte](https://github.com/airbytehq/airbyte) — **Intermediate**. Synchronize operational sources with warehouses and storage.
387. [cvat-ai/cvat](https://github.com/cvat-ai/cvat) — **Intermediate**. Label images, video and other datasets for supervised training.
388. [cleanlab/cleanlab](https://github.com/cleanlab/cleanlab) — **Intermediate**. Detect problematic labels and other data-quality issues.
389. [apache/spark](https://github.com/apache/spark) — **Intermediate**. Run distributed transformations and feature-engineering jobs.
390. [apache/kafka](https://github.com/apache/kafka) — **Intermediate**. Operate append-only event streaming workflows.
391. [duckdb/duckdb](https://github.com/duckdb/duckdb) — **Intermediate**. Query analytical data with an embedded database.
392. [dbt-labs/dbt](https://github.com/dbt-labs/dbt) — **Intermediate**. Build versioned SQL transformation models with tests.
393. [dlt-hub/dlt](https://github.com/dlt-hub/dlt) — **Intermediate**. Load data into analytics systems from Python pipelines.
394. [apache/beam](https://github.com/apache/beam) — **Intermediate**. Express portable batch and streaming processing applications.
395. [apache/flink](https://github.com/apache/flink) — **Intermediate**. Implement stateful distributed stream processing.
396. [apache/iceberg](https://github.com/apache/iceberg) — **Intermediate**. Study interoperable table metadata and snapshot management.
397. [delta-io/delta](https://github.com/delta-io/delta) — **Intermediate**. Manage transactional tables for analytical data lakes.
398. [apache/parquet-format](https://github.com/apache/parquet-format) — **Intermediate**. Learn the columnar storage format used in analytical data processing.
399. [apache/arrow](https://github.com/apache/arrow) — **Intermediate**. Exchange columnar data efficiently across computation systems.
400. [treeverse/dvc](https://github.com/treeverse/dvc) — **Intermediate**. Version datasets and training artifacts with reproducible pipelines.
401. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) — **Intermediate**. Collect web content as structured input to agent pipelines.
402. [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) — **Intermediate**. Orchestrate and retry Python data workflows.
403. [vectordotdev/vector](https://github.com/vectordotdev/vector) — **Intermediate**. Collect and route high-volume telemetry data.
404. [kedro-org/kedro](https://github.com/kedro-org/kedro) — **Intermediate**. Organize data transformations into reproducible Python pipelines.
405. [PRQL/prql](https://github.com/PRQL/prql) — **Intermediate**. Express data transformations in a composable query language.
406. [mage-ai/mage-ai](https://github.com/mage-ai/mage-ai) — **Intermediate**. Build and run transformation and integration workflows.
407. [Zipstack/unstract](https://github.com/Zipstack/unstract) — **Intermediate**. Turn unstructured documents into records suitable for ETL.
408. [jitsucom/jitsu](https://github.com/jitsucom/jitsu) — **Intermediate**. Collect event data for analytics and downstream processing.
409. [awslabs/deequ](https://github.com/awslabs/deequ) — **Intermediate**. Assert measurable data-quality constraints in Spark.
410. [nextflow-io/nextflow](https://github.com/nextflow-io/nextflow) — **Intermediate**. Build portable data-driven compute workflows.
411. [argilla-io/distilabel](https://github.com/argilla-io/distilabel) — **Intermediate**. Generate and process synthetic feedback and training datasets.
412. [apache/devlake](https://github.com/apache/devlake) — **Intermediate**. Collect development-system telemetry for analytics.
413. [OpenDCAI/DataFlow](https://github.com/OpenDCAI/DataFlow) — **Advanced**. Compose model-assisted data preparation pipelines.
414. [pachyderm/pachyderm](https://github.com/pachyderm/pachyderm) — **Advanced**. Version datasets and track data pipeline changes.
415. [huggingface/datatrove](https://github.com/huggingface/datatrove) — **Advanced**. Prepare and filter large model-training corpora using reusable stages.

## Security

Design safeguards for secrets, privacy, dependencies, model inputs and AI application security.

416. [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) — **Intermediate**. Implement configurable safety policies for model dialogue.
417. [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) — **Intermediate**. Validate structured outputs using explicit constraints.
418. [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) — **Intermediate**. Detect and redact personal information in application data before ingestion.
419. [NVIDIA/garak](https://github.com/NVIDIA/garak) — **Intermediate**. Probe language models for failure modes and assess defensive safeguards.
420. [protectai/modelscan](https://github.com/protectai/modelscan) — **Intermediate**. Scan serialized machine-learning artifacts before loading.
421. [microsoft/PyRIT](https://github.com/microsoft/PyRIT) — **Intermediate**. Evaluate model application safeguards in authorized controlled tests.
422. [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) — **Intermediate**. Read guidance on common risks in language-model application design.
423. [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) — **Intermediate**. Review secure application development and authentication practices.
424. [OWASP/ASVS](https://github.com/OWASP/ASVS) — **Intermediate**. Use a checklist for verifying application security controls.
425. [semgrep/semgrep](https://github.com/semgrep/semgrep) — **Intermediate**. Run static analysis rules during development.
426. [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) — **Intermediate**. Detect accidentally committed credentials.
427. [aquasecurity/trivy](https://github.com/aquasecurity/trivy) — **Intermediate**. Check containers and dependencies for known vulnerabilities.
428. [sigstore/cosign](https://github.com/sigstore/cosign) — **Intermediate**. Verify artifact signatures and provenance.
429. [anchore/grype](https://github.com/anchore/grype) — **Intermediate**. Review container and package vulnerability findings.
430. [pypa/pip-audit](https://github.com/pypa/pip-audit) — **Intermediate**. Audit Python dependencies against known vulnerabilities.
431. [open-policy-agent/opa](https://github.com/open-policy-agent/opa) — **Intermediate**. Enforce application policy using declarative rules.
432. [Infisical/infisical](https://github.com/Infisical/infisical) — **Intermediate**. Manage access to secrets and application credentials.
433. [hashicorp/vault](https://github.com/hashicorp/vault) — **Intermediate**. Study secret management and credential lifecycle controls.
434. [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) — **Intermediate**. Review agent skill definitions for security concerns.
435. [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — **Intermediate**. Analyze group fairness metrics in predictive systems.
436. [trailofbits/fickling](https://github.com/trailofbits/fickling) — **Advanced**. Inspect pickle serialization for risky operations.
437. [OpenMined/PySyft](https://github.com/OpenMined/PySyft) — **Advanced**. Explore privacy-preserving distributed data analysis.
438. [google/differential-privacy](https://github.com/google/differential-privacy) — **Advanced**. Build statistics with formal privacy guarantees.
439. [tensorflow/privacy](https://github.com/tensorflow/privacy) — **Advanced**. Experiment with privacy-preserving neural network training.
440. [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) — **Advanced**. Study differentially private training in PyTorch.

## Multimodal

Work with text, visual inputs, audio, document parsing and generative media.

441. [opencv/opencv](https://github.com/opencv/opencv) — **Beginner**. Build image-processing and visual recognition fundamentals.
442. [openai/whisper](https://github.com/openai/whisper) — **Intermediate**. Transcribe speech and compare recognition behavior across audio examples.
443. [NVIDIA-NeMo/Speech](https://github.com/NVIDIA-NeMo/Speech) — **Intermediate**. Explore speech recognition, synthesis and speech-model tooling.
444. [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) — **Intermediate**. Experiment with prompt-directed image segmentation.
445. [facebookresearch/sam2](https://github.com/facebookresearch/sam2) — **Intermediate**. Study visual segmentation across images and video.
446. [openai/CLIP](https://github.com/openai/CLIP) — **Intermediate**. Compare learned image and text representations.
447. [mlfoundations/open_clip](https://github.com/mlfoundations/open_clip) — **Intermediate**. Train and evaluate open implementations of contrastive vision-language models.
448. [huggingface/diffusers](https://github.com/huggingface/diffusers) — **Intermediate**. Build image, video and audio generation pipelines with diffusion architectures.
449. [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) — **Intermediate**. Train and evaluate visual object detection and segmentation models.
450. [roboflow/supervision](https://github.com/roboflow/supervision) — **Intermediate**. Compose computer vision post-processing and annotation utilities.
451. [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) — **Intermediate**. Build perception pipelines for streaming sensor and media inputs.
452. [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) — **Intermediate**. Extract text from document images using OCR.
453. [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR) — **Intermediate**. Experiment with multilingual optical character recognition.
454. [facebookresearch/detectron2](https://github.com/facebookresearch/detectron2) — **Intermediate**. Build and evaluate object detection and segmentation architectures.
455. [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection) — **Intermediate**. Experiment with configurable object detection research frameworks.
456. [open-mmlab/mmsegmentation](https://github.com/open-mmlab/mmsegmentation) — **Intermediate**. Study semantic segmentation models and training pipelines.
457. [open-mmlab/mmpose](https://github.com/open-mmlab/mmpose) — **Intermediate**. Train and evaluate keypoint and pose-estimation models.
458. [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) — **Intermediate**. Prepare structured document content for model applications.
459. [docling-project/docling](https://github.com/docling-project/docling) — **Intermediate**. Convert document formats into consistent machine-readable representations.
460. [opendatalab/MinerU](https://github.com/opendatalab/MinerU) — **Intermediate**. Parse complex documents into downstream model-ready formats.
461. [datalab-to/surya](https://github.com/datalab-to/surya) — **Intermediate**. Experiment with OCR, layout and reading-order recognition.
462. [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) — **Intermediate**. Run efficient local speech recognition in C and C++.
463. [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) — **Intermediate**. Experiment with accelerated Whisper transcription.
464. [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain) — **Intermediate**. Study speech-processing research implementations.
465. [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) — **Intermediate**. Deploy speech recognition and synthesis using ONNX runtimes.
466. [librosa/librosa](https://github.com/librosa/librosa) — **Intermediate**. Extract acoustic features and analyze audio signals.
467. [pytorch/audio](https://github.com/pytorch/audio) — **Intermediate**. Learn audio transformations and speech model utilities.
468. [JIA-Lab-research/MGM](https://github.com/JIA-Lab-research/MGM) — **Intermediate**. Inspect data and architecture for multimodal generative models.
469. [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) — **Advanced**. Study visual instruction tuning and multimodal conversation.
470. [OpenGVLab/InternVL](https://github.com/OpenGVLab/InternVL) — **Advanced**. Explore vision-language architectures and training recipes.

## Interview & System Design

Practice programming and distributed-system design; translate projects into interview-ready explanations.

471. [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) — **Beginner**. Follow a structured preparation path for software engineering interviews.
472. [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) — **Beginner**. Learn large-scale system architecture through explanations and design exercises.
473. [trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms) — **Beginner**. Review fundamental data structures and algorithms with annotated implementations.
474. [kamyu104/LeetCode-Solutions](https://github.com/kamyu104/LeetCode-Solutions) — **Beginner**. Practice algorithmic problems through an extensive solution collection.
475. [yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook) — **Beginner**. Prepare for technical interviews using structured topic guides and practice advice.
476. [yangshun/front-end-interview-handbook](https://github.com/yangshun/front-end-interview-handbook) — **Beginner**. Strengthen web engineering fundamentals and interview knowledge.
477. [TheAlgorithms/Java](https://github.com/TheAlgorithms/Java) — **Beginner**. Study algorithm implementations in Java for language-independent problem solving.
478. [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) — **Beginner**. Practice programming fundamentals through open interactive curricula.
479. [public-apis/public-apis](https://github.com/public-apis/public-apis) — **Beginner**. Explore public API options for building portfolio projects and integrations.
480. [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) — **Beginner**. Find freely available programming books organized by subject and language.
481. [kdn251/interviews](https://github.com/kdn251/interviews) — **Intermediate**. Review algorithms, common interview topics, and computing fundamentals.
482. [h5bp/Front-end-Developer-Interview-Questions](https://github.com/h5bp/Front-end-Developer-Interview-Questions) — **Intermediate**. Review web fundamentals and engineering interview prompts.
483. [Awesome-Interview/awesome-interview-questions](https://github.com/Awesome-Interview/awesome-interview-questions) — **Intermediate**. Browse technical interview preparation resources across disciplines.
484. [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability) — **Intermediate**. Study scalability patterns and engineering lessons from production systems.
485. [bregman-arie/devops-exercises](https://github.com/bregman-arie/devops-exercises) — **Intermediate**. Practice infrastructure, cloud, networking, and DevOps interview questions.
486. [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) — **Intermediate**. Deepen system understanding by rebuilding foundational software tools.
487. [dair-ai/ML-YouTube-Courses](https://github.com/dair-ai/ML-YouTube-Courses) — **Intermediate**. Identify course materials for reviewing machine-learning interview foundations.
488. [neetcode-gh/leetcode](https://github.com/neetcode-gh/leetcode) — **Intermediate**. Review interview-style algorithm problems and implementation patterns.
489. [doocs/leetcode](https://github.com/doocs/leetcode) — **Intermediate**. Study algorithm problems through solutions in multiple programming languages.
490. [CyC2018/CS-Notes](https://github.com/CyC2018/CS-Notes) — **Intermediate**. Review computer science topics relevant to technical interviews.
491. [ashishps1/awesome-leetcode-resources](https://github.com/ashishps1/awesome-leetcode-resources) — **Intermediate**. Find organized algorithm practice and coding interview learning resources.
492. [checkcheckzz/system-design-interview](https://github.com/checkcheckzz/system-design-interview) — **Intermediate**. Explore architecture and distributed-system interview considerations.
493. [prasadgujar/low-level-design-primer](https://github.com/prasadgujar/low-level-design-primer) — **Intermediate**. Practice object modeling and low-level design exercises.
494. [ashishps1/awesome-system-design-resources](https://github.com/ashishps1/awesome-system-design-resources) — **Intermediate**. Explore system-design learning and practical architecture examples.
495. [ashishps1/awesome-low-level-design](https://github.com/ashishps1/awesome-low-level-design) — **Intermediate**. Practice object-oriented design and low-level architecture.
496. [madd86/awesome-system-design](https://github.com/madd86/awesome-system-design) — **Advanced**. Discover reference material for designing complex software systems.
497. [danluu/post-mortems](https://github.com/danluu/post-mortems) — **Advanced**. Learn reliability lessons from documented technology incidents.
498. [alex/what-happens-when](https://github.com/alex/what-happens-when) — **Advanced**. Study the layered networking and systems events triggered by a browser request.
499. [jepsen-io/jepsen](https://github.com/jepsen-io/jepsen) — **Advanced**. Investigate correctness testing for distributed data systems.
500. [a8m/golang-cheat-sheet](https://github.com/a8m/golang-cheat-sheet) — **Advanced**. Review practical Go syntax and engineering language fundamentals.

