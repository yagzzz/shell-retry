def test_readme(source_root):
    with source_root.joinpath('docs', 'rules.md').open(encoding='utf-8') as f:
        readme = f.read()

        bundled = source_root.joinpath('thefuck') \
                             .joinpath('rules') \
                             .glob('*.py')

        for rule in bundled:
            if rule.stem != '__init__':
                assert rule.stem in readme, \
                    'Missing rule "{}" in docs/rules.md'.format(rule.stem)
