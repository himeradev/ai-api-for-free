# 🇺🇸 | Free API for AI

#### CHANGELOG (Ver. 1.1)
**• Added new endpoint for update models**

**• An auto-update models on script start**

*There are dozens of paid AI models available in this repository!*

*Interaction with AI occurs through the llmf library.*

#### Installing dependencies:
```
pip install -r requirements.txt
```

#### Endpoints:

> GET /v1?request=Hi&model=best - ask model.

> GET /v1/models - get json response with models list.

> POST /v1/chat/completions - endpoint for OpenAI SDK.

> GET /v1/update_models - update models statuses, get new alive models.

## Examples:

**Create request to automatic best AI model with OpenAI SDK.**

```
import openai
from openai import OpenAI

client = OpenAI(base_url="0.0.0.0:1111/v1", api_key="1234")

response = client.chat.completions.create(
    model="best", // automatic best model
    messages=[{"role": "user", "content": "Say about ocean."}]
)

print(response.choices[0].message.content)
```

**Get all alive models with OpenAI SDK.**

```
import openai
from openai import OpenAI

client = OpenAI(base_url="0.0.0.0:1111/v1", api_key="1234")

model_names = [m.id for m in client.models.list().data]
print(model_names)
```
