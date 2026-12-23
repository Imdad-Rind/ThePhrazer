# ThePhrazer: Project Concept and Plan

## What the project is

ThePhrazer is a small phrase-generation project: enter a word or short expression and get useful phrases built around it. The original idea remains the point of the project. A language model is a practical way to explore that idea today, not a reason to turn it into a large platform.

The goal is to make a focused, enjoyable demo, learn by building it, and share it with people who may find it useful. It does not need to become a business or scale to a large audience.

## First version

The first version should let someone:

1. Enter one word or a short expression.
2. Choose a style: **poetic**, **marketing**, or **everyday**.
3. Generate five short phrase suggestions.
4. Copy a suggestion or generate another set.

Keep the initial experience to one page and one generation request at a time. Start with one output language—English is a reasonable default if that matches the intended audience—and consider language selection later.

### Example

**Word:** rain  
**Style:** poetic

- Rain stitches silver lines across the evening.
- The quiet song of rain softens the city.
- Rain gathers the sky into a thousand small mirrors.

The exact output will vary by model. This example describes the intended shape and tone, not a required response.

## Design principles

- **Keep the original scope.** The core is word-in, phrase ideas out.
- **Make style meaningful.** Each style should change tone and purpose, not just label the same generic results.
- **Keep outputs concise.** Suggestions should be easy to scan, copy, and reuse.
- **Be honest about generation.** Results can be awkward or off-topic; allow regeneration and avoid promising perfect writing.
- **Keep the project lightweight.** Prefer a small working demo over accounts, databases, analytics, or elaborate infrastructure.

## Suggested tools and architecture

For a simple first implementation:

- **Frontend:** plain HTML, CSS, and JavaScript.
- **Backend:** Python with FastAPI, exposing a single phrase-generation endpoint.
- **Model:** try a hosted Qwen model first, if its current free allowance and terms suit the project. Chinese-developed models can generate English, but test the actual outputs rather than assuming quality.
- **Model connection:** use the provider's official SDK or compatible API. Keep provider-specific setup small until there is a reason to support multiple providers.

The browser sends the word, style, and target language to the backend. The backend builds the model request and returns a structured list of phrases. Keep the model API key in a server-side environment variable; never put it in frontend code or commit it to GitHub.

Free quotas, model availability, and provider terms can change. Check them before choosing a provider. If a hosted option is no longer suitable, reassess then; running a model locally with a tool such as Ollama is an alternative, but adds hardware and setup requirements.

## Generation behavior

The model instruction should ask for:

- Five distinct, natural-sounding phrases.
- The selected style and target language.
- A meaningful connection to the submitted word or expression.
- No extra explanation unless the interface explicitly asks for it.
- A predictable response format, such as a JSON object containing a `phrases` array.

Validate the input and model response on the backend. Set a reasonable input length, output length, and request timeout. Show a clear error if the provider is unavailable or returns an unusable response; do not silently present an error as successful generation.

## Model evaluation

Before settling on a model, try a small, repeatable set of inputs: concrete words, abstract words, and short expressions. Check each style for:

- Relevance to the input.
- Natural phrasing in the target language.
- A noticeable difference in tone between styles.
- Variety between the five suggestions.
- Reasonable response time and consistency.

Record a few good and poor examples in the project notes or tests. The model's free-tier limit is only one part of the choice; output quality and the provider's terms matter too.

## Privacy and cost

- Do not store prompts or generated phrases in the first version.
- Do not log API keys or full provider requests containing secrets.
- Add a modest request limit if the demo is exposed publicly, to reduce accidental or automated usage.
- Keep the generation request short and limit the number of results to help stay within provider quotas.
- Explain in the README which model provider is used and that generated content is sent to that provider.

## Build plan

### 1. Make the project understandable

- Expand the README with the purpose, sample input/output, current status, and planned first version.
- Document local setup and how to configure the model API key without exposing it.

### 2. Build the generation endpoint

- Create the FastAPI app and one endpoint for word, style, and language.
- Connect one chosen model provider.
- Validate inputs and return five phrases in a predictable format.
- Add focused tests for valid requests, invalid input, and malformed or failed model responses.

### 3. Build the page

- Add a text input, style selector, generate button, loading state, and results area.
- Add copy and regenerate actions.
- Make provider errors and empty results clear to the user.

### 4. Try it with people

- Deploy a small demo only after the backend key is safely configured.
- Ask a few people to try different words and styles.
- Use their feedback to improve the prompts and interface before adding features.

## First-version completion checklist

- A person can enter a word, choose a style, and receive five phrases.
- The styles produce meaningfully different tones in the chosen language.
- Results can be copied and regenerated.
- Invalid input and provider failures are reported clearly.
- The API key remains server-side and is not committed.
- Setup, model-provider configuration, limitations, and a working demo link are documented when available.

## Ideas to defer

Keep these out of the first version unless real use gives a reason to add them:

- User accounts, saved history, and a database.
- Multiple model providers or a complex model-selection UI.
- Many more styles, languages, or advanced controls.
- Payments, analytics, or scaling infrastructure.

The project is successful as a finished, understandable experiment that someone else can try. Stars may follow from a clear README and a working demo, but they are not a requirement for the project to be worthwhile.
