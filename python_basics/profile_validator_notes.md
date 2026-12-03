# TypeScript to Python: Profile Validator

1. **Profile shape:** The TypeScript `UserProfile` type becomes a Python dictionary containing `id`, `username` and an optional `settings` dictionary.

2. **Test users:** Brian has notifications set to `True`, Alex has no `settings`, and Jordan has `settings` but no `notifications`.

3. **isNotified:** The TypeScript `isNotified(user)` function becomes `is_notified(user)` in Python. Python uses `def` to define functions.

4. **Missing data:** TypeScript uses optional chaining (`?.`) and nullish coalescing (`??`). Python can use dictionary `.get()` with a default value to safely handle missing keys. Python represents missing values with `None`, while the function should return the Boolean value `False`.
