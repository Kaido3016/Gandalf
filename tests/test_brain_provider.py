from Brain.brain import Main_Brain


class StubProvider:
    def __init__(self, response):
        self.response = response
        self.prompts = []

    def generate(self, prompt):
        self.prompts.append(prompt)
        return self.response


def test_main_brain_uses_injected_provider():
    provider = StubProvider("hello from stub")
    assert Main_Brain("Jarvis, say hello", provider=provider) == "hello from stub"
    assert provider.prompts == ["Jarvis, say hello"]


def test_main_brain_rejects_empty_prompt_without_provider_call():
    provider = StubProvider("unused")
    assert Main_Brain("  ", provider=provider) == "Please provide a request."
    assert provider.prompts == []
