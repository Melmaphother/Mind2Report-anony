<div align="center">
  <h1>
        📊 Mind2Report: Expert-Level Commercial Report Synthesis via <br> A Cognitive Deep Research Agent
  </h1>
</div>

---

## 📖 Abstract

Synthesizing informative commercial reports from massive and noisy web sources is critical for high-stakes business decisions. Although recent deep research agents (DRAs) achieve notable progress, their reports remain limited in quality, reliability, and coverage. These mainly stem from ambiguous intents that cause search drift, retrieved web content that rapidly saturates the context window, and single-pass synthesis that limits report comprehensiveness. In this work, we propose Mind2Report, a cognitive deep research agent that emulates commercial analysts to synthesize expert-level reports. Mind2Report first probes fine-grained commercial intent to establish a structured outline, then recursively explores web sources and distills validated evidence into research memory to preserve context efficiency. Meanwhile, the research memory and outline continuously co-evolve, refining the report structure to avoid rigid initial planning. Finally, Mind2Report iteratively synthesizes the report based on the evolving outline and accumulated evidence. Together, these designs enable reliable and context-efficient long-horizon commercial deep research. To rigorously evaluate commercial DRAs, we further construct QRC-Eval, comprising 200 real-world commercial tasks and a holistic evaluation framework covering report quality, reliability, and coverage. Extensive experiments demonstrate that Mind2Report consistently outperforms leading proprietary and open-source DRAs, while ablations verify the effectiveness of each module and further analyze the challenges they address. We expect this work to advance the development of commercial deep research agents. Our code and data are available.


## ✨ Motivation

<img src="assets/motivation.png" align="left" width="55%"/>

**Mind2Report** follows how a **commercial analyst** works: clarify intent → plan an outline → search and take notes → write section by section.

Existing DRAs often fail because:
- 🎯 **Ambiguous queries** → search drifts off topic
- 📚 **Too much raw web text** → context window fills up
- ✍️ **Single-pass writing** → weak coverage and citations

Mind2Report keeps research compact and on track via an **evolving outline + validated memory**, and produces reports that are high-quality, reliable, and decision-ready.

<br clear="left"/>


## 🌟 Framework

<div align="center">
<img src="assets/framework.png" width="95%"/>
<p><em>Figure 2: Overview of Mind2Report.</em></p>
</div>

Mind2Report maintains **intent**, **outline**, **research memory**, and **citations** throughout the pipeline. Three modules:

- **Intent-Driven Outline Formulation** — Clarify the business query, do a light background search, and build a chapter-level outline as a flexible scaffold (not a fixed plan).

- **Memory-Outline Co-Evolving Search** — Search agents explore the web per outline section, distill evidence, and check **integrity**, **freshness**, and **plurality** before writing to memory. Memory and outline update together so later search targets real gaps without flooding the main agent’s context.

- **Coherent-Preserved Iterative Synthesis** — Write the report section by section from outline + memory, keep cross-section flow, and attach traceable citations.


## 🚀 Quick Start

This guide provides step-by-step instructions to set up the environment, configure APIs, and run Mind2Report.

### 1. Environment Setup

We recommend using Conda to manage dependencies. Ensure you have Python 3.10+ installed.

```bash
git clone <repo_url>

# Navigate into the cloned repository directory.
cd Mind2Report

# Create a new conda environment.
conda create -n mind2report python=3.10

# Activate the environment.
conda activate mind2report

# Install all dependencies.
pip install -r requirements.txt
```

### 2. Configuration

Mind2Report requires configuration for LLM APIs and search tools. Edit the configuration files in `src/config/`:

**LLM Configuration** (`src/config/llms.toml`):
```toml
[planner]
api_base = "your-api-base"
api_key = "your-api-key"
model = "Deepseek-R1"  # Recommended: reasoning LLM

[basic]
api_base = "your-api-base"
api_key = "your-api-key"
model = "DeepSeek-V3.1"
```

**Search Configuration** (`src/config/search.toml`):
```toml
[search]
jina_api_key = "your-jina-api-key"  # Get from https://jina.ai/
# or
tavily_api_key = "your-tavily-api-key"  # Get from https://tavily.com/
```

### 3. Run Mind2Report

Start the interactive deep research agent:

```bash
python -m src.run
```

The system will guide you through:
1. Enter your research query
2. (Optional) Answer clarifying questions for better results
3. Wait for the agent to perform deep research
4. Receive your comprehensive report in Markdown and HTML formats


## 💪 Performance

<div align="center">
<img src="assets/performance.png" width="100%"/>
<p><em>Table 1: Performance Comparison on QRC-Eval</em></p>
</div>

We evaluate Mind2Report against baselines across three dimensions: **Quality** (relevance and structure), **Reliability** (hallucination, temporality, consistency), and **Coverage** (breadth and depth). The table compares Mind2Report with:

- **Proprietary DRAs**: o3 Deep Research, o4-mini Deep Research, Gemini Deep Research, Grok Deep Search, Perplexity Deep Research
- **Open-source Training-based DRAs**: WebThinker, MiroThinker, Tongyi-DeepResearch  
- **Open-source Workflow-based DRAs**: MiroFlow, OpenManus, OWL

Mind2Report achieves **Rank 1.00** (best average rank), with **75.42%** relevance, **85.24%** structure score, and only **6.12%** hallucination rate—significantly outperforming all baselines including commercial systems like o3 and Gemini Deep Research.


## 📋 Example Output

<div align="center">
<img src="assets/example.png" width="100%"/>
<p><em>Figure 3: Example of Generated Commercial Report</em></p>
</div>

The figure shows a sample commercial report generated by Mind2Report on the topic **"NVIDIA H100 vs. AMD MI300X: Comparative Analysis for Large-Scale Foundational Model Training in 2025"**. The report features:

- 📋 **Structured Sections**: Organized chapters including Industry Overview, Market Landscape, Leading Players Analysis, and Strategic Implementation Guidance
- 📊 **Data Tables**: SWOT analysis comparing strengths, weaknesses, opportunities, and threats of both platforms
- 📈 **Visualizations**: Charts comparing real-world computational efficiency (FP8/BF16 TFLOPs) and memory architecture
- 🔗 **Proper Citations**: All claims are backed by numbered references with source URLs
- 📄 **Decision-Ready Content**: Actionable insights for infrastructure decision-makers


## 🙏 Acknowledgement

This repo is built on pioneer works. We appreciate the following GitHub repos and resources:

- [LangGraph](https://github.com/langchain-ai/langgraph) - State machine framework for LLM applications

- [Jina AI](https://jina.ai/) - Web reading and search APIs

- [Tavily](https://tavily.com/) - AI-powered search API

