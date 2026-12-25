from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Literal:
    value: str

    def matches(self, ch: str) -> bool:
        return self.value == ch


@dataclass(frozen=True, slots=True)
class Wildcard:
    def matches(self, ch: str) -> bool:
        return len(ch) == 1


@dataclass(frozen=True, slots=True)
class Star:
    inner: Token

    def matches(self, ch: str) -> bool:
        return self.inner.matches(ch)


@dataclass(frozen=True, slots=True)
class Group:
    tokens: tuple[Token, ...]

    def matches(self, ch: str) -> bool:
        return all(token.matches(ch) for token in self.tokens)


type Character = Literal | Wildcard
type Operator = Star
type Token = Character | Operator | Group


@dataclass(frozen=True, slots=True)
class Pattern:
    group: Group

    @classmethod
    def parse(cls, pattern: str) -> Pattern:
        tokens: list[Token] = []

        for character in pattern:
            match character:
                case ".":
                    tokens.append(Wildcard())
                case "*":
                    if not tokens:
                        raise ValueError("Leading '*' has no preceding token")
                    tokens[-1] = Star(inner=tokens[-1])
                case _:
                    tokens.append(Literal(character))

        return cls(tuple(tokens))


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        pattern = Pattern.parse(p)

        for token in pattern.tokens:
            match token:
                case Literal(value):
                    print(f"Literal: {value}")
                case Wildcard():
                    print("Wildcard")
                case Star(inner):
                    print(f"Star wrapping {inner}")
                case Group(tokens):
                    print(f"Group of {len(tokens)} tokens")

        return True
