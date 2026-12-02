"""Setup script for maildaemon package."""

import boilerplates.setup


class Package(boilerplates.setup.Package):
    """Package metadata."""

    name = 'maildaemon'
    description = 'Multi-server mail filtering daemon supporting IMAP, POP and SMTP.'
    url = 'https://github.com/mbdevpl/maildaemon'
    classifiers = [
        'Development Status :: 1 - Planning',
        'Environment :: Console',
        'Intended Audience :: Developers',
        'Natural Language :: English',
        'Operating System :: POSIX :: Linux',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
        'Programming Language :: Python :: 3 :: Only',
        'Topic :: Utilities',
        'Typing :: Typed']
    install_requires = []


if __name__ == '__main__':
    Package.setup()
