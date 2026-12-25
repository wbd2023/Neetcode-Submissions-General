from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Literal:
    value: str

    def matches(self, text: str) -> bool:
        return self.value == text


@dataclass(frozen=True, slots=True)
class Wildcard:
    def matches(self, text: str) -> bool:
        return len(text) == 1


@dataclass(frozen=True, slots=True)
class Star:
    inner: Token

    def matches(self, text: str) -> bool:
        return self.inner.matches(text)


@dataclass(frozen=True, slots=True)
class Group:
    tokens: tuple[Token, ...]

    def matches(self, text: str) -> bool:
        token_idx = 0
        text_idx = 0

        while token_idx <= len(self.tokens) - 1 and text_idx <= len(text) - 1:
            token = self.tokens[token_idx]
            char = text[text_idx]

            if token.matches(char):
                token_idx += 1
                text_idx += 1
                continue

            if token_idx - 1 < 0:
                return False

            prev_token_idx = token_idx - 1
            prev_token = self.tokens[prev_token_idx]

            if isinstance(prev_token, Star) and prev_token.matches(char):
                token_idx += 1
                text_idx += 1
                continue

        if token_idx >= len(self.tokens) - 1 and text_idx >= len(text) - 1:
            return True

        return False


type Character = Literal | Wildcard
type Operator = Star
type Token = Character | Operator | Group


def parse(pattern: str) -> Group:
    tokens: list[Token] = []

    for char in pattern:
        match char:
            case ".":
                tokens.append(Wildcard())

            case "*":
                if not tokens:
                    raise ValueError("Leading '*' has no preceding token")

                tokens[-1] = Star(inner=tokens[-1])

            case _:
                tokens.append(Literal(char))

    return Group(tuple(tokens))


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        return parse(p).matches(s)
