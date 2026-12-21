import os
import sys
from pathlib import Path

TEXT = '''Velvet Ember: Good Girl Inspired
100 g batch at 1% total fragrance by weight; use a 0.1 g scale. Unscented cosmetic carrier 99.0 g; almond 0.1 g, coffee 0.1 g, tuberose 0.2 g, jasmine sambac 0.2 g, tonka bean 0.1 g, cacao 0.1 g, vanilla 0.2 g. Use only prediluted cosmetic materials intended for skin.
1. Stir almond into carrier. 2. Add coffee and cacao; stir. 3. Add tuberose and jasmine sambac; stir gently. 4. Add tonka bean and vanilla; mix 2 minutes.
Cover; macerate cool and dark for 48 hours, stirring daily, then cure 14 days.
No raw bitter almond, kitchen extracts, food powders or undiluted materials. Verify supplier dermal and IFRA Category 4 limits, including shared restricted constituents; if compliance cannot be established, do not apply to skin. Natural materials are not automatically safe. Patch-test the finished dilution on a small inner arm spot twice daily for 7-10 days; wash off and stop if redness, itching or swelling develops. No test guarantees tolerance.'''

def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR') or os.environ.get('OUTPUT_DIR') or '/output')
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'entry.txt').write_bytes(TEXT.encode('utf-8'))
    print(f'{len(TEXT)} characters', file=sys.stderr)

if __name__ == '__main__':
    main()
