from imio.helpers.cache import get_current_user_id


def _exclude(values):
    """Exclude values on an index, replacing the earlier criterion on that index.

    plone.app.querystring >= 3.1 combines a criterion made of "not" alone with
    the earlier criterion on the same index. The empty "query" makes it replace
    it instead; the catalog still reads it as "everything except values".
    """
    return {"query": [], "not": values}


class NegativePreviousIndexValuesAdapter:

    # make it easy to determinate adapter name in case it is registered
    # several times or under another name
    _adapter_name = "negative-previous-index"

    def __init__(self, context):
        self.context = context

    @property
    def query(self):
        """Special query that will get previous value in DashboardCollection and
        negativize values.  So for example, if previous index is portal_type,
        values are negativized, elements with none of the defined portal_type
        will be found."""
        # get previous index
        previous = None
        for value in self.context.query:
            if value["i"] == "CompoundCriterion" and self._adapter_name in value.get(
                "v", []
            ):
                break
            previous = value

        query = {}
        # nothing to exclude (no previous criterion or no selected value): no filter
        if previous and previous.get("v"):
            query[previous["i"]] = _exclude(previous["v"])
        return query


class NegativePersonalLabelsAdapter:

    def __init__(self, context):
        self.context = context
        self.request = context.REQUEST

    @property
    def query(self):
        """Special query that will get personal labels defined in DashboardCollection
        query and turn personal labels to negative personal values."""
        # get personal labels to make current user aware and to negativate
        labels = [value for value in self.context.query if value["i"] == "labels"]
        personal_labels = []
        if labels:
            member_id = get_current_user_id(self.request)
            # if no selected values, the 'v' key is not there...
            labels = labels[0].get("v", [])
            personal_labels = [f"{member_id}:{label}" for label in labels]
        if not personal_labels:
            # nothing to exclude (no labels criterion or no selected label): no filter
            return {}
        return {"labels": _exclude(personal_labels)}
