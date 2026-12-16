Changelog
=========


1.0.0 (unreleased)
------------------

- Added unit and robot tests for Plone 6.2 (criterion, query parser, setup and
  uninstall, negative adapters).
  [boulch, chris-adam, laulaz]
- Documented that uninstalling keeps the criterion in existing Collections.
  [laulaz]
- `negative-previous-index` and `negative-personal-labels` add no filter when
  there is nothing to exclude (no previous or `labels` criterion, or no selected
  value): their empty exclusion found nothing.
  [chris-adam]
- `negative-previous-index` and `negative-personal-labels` replace the earlier
  criterion on the same index again: since plone.app.querystring 3.1 (Plone
  6.2), their exclusion was combined with it, so they found nothing or the wrong
  items.
  [chris-adam]
- Do not break in `negative-personal-labels` when the query has no `labels`
  criterion.
  [laulaz]
- Declared `plone.app.querystring`, `plone.browserlayer` and `plone.registry` as
  runtime dependencies.
  [laulaz]
- Migrated from obsolete `ftw.labels` to `collective.labels`.
  [laulaz]
- Ported the code to Plone 6.2 and Python 3: `@implementer`, Plone 6 imports, no
  more `archetypes.querywidget` nor Zope 2 product registration.
  [boulch, chris-adam, laulaz]
- Added an uninstall profile removing the browser layer and the 'Filter'
  criterion registry records, and removed the empty `post_install` step. The
  default profile version goes from 2 to 1000.
  [boulch, chris-adam, laulaz]
- Moved the buildout, tox and GitHub Actions to plone.meta and Plone 6.2 on
  Python 3.11 to 3.14, switched to PEP 420 native namespace packages, and
  pointed the README badge to the plone.meta workflow; dropped Plone 4.3 and
  Python 2.7 support.
  [boulch, chris-adam, laulaz]

0.7 (2023-04-12)
----------------

- Do not break in `negative-previous-index` when some filters does not have
  values (so the `'v'` is not there in the query).
  [gbastien]

0.6 (2023-02-13)
----------------

- Added `negative-previous-index` and `negative-personal-labels` default adapters.
  Rely on `imio.helpers`. Removed dependency on `unittest2`.
  [gbastien]

0.5 (2021-04-20)
----------------

- Add Transifex.net service integration to manage the translation process.
  [macagua]
- Add Spanish translation
  [macagua]

0.4 (2018-08-31)
----------------

- When getting the adapter, if context is not the Collection, try to get real context
  following various cases.  This is the case when using Collection
  from plone.app.contenttypes.
  [gbastien]
- Do not use a SelectionWidget to render the querystring widget as it does not
  exist anymore for plone.app.contenttypes Collection.
  Use the MultipleSelectionWidget.  This way finally we may select several
  filters to build the query.
  [gbastien]
- When using 'not' in queries for ZCatalog 3, 'query' level must be replaced by 'not' in query dictionary.
  [sgeulette]

0.3 (2016-12-08)
----------------

- Return clear message when a query format is not plone.app.querystring compliant.
  [gbastien]


0.2 (2015-09-04)
----------------

- Raise a KeyError if the format of the query returned by the named adapter
  is not compliant with what is returned by
  plone.app.querystring.queryparser.parseFormquery, this way it behaves
  correctly with collective.eeafaceted.collectionwidget.
  [gbastien]


0.1 (2015-06-02)
----------------

- Initial release.
  [IMIO]
