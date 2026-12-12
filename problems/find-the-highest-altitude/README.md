**Approach:**
- Track running altitude (`current`) starting from 0.
- Maintain the maximum altitude encountered (`max_alt`), initialized to 0 (ground level).
- Update `max_alt` whenever `current` exceeds it.

**Edge Cases:**
- All negative gains: Correctly returns 0 (initial ground level is highest).