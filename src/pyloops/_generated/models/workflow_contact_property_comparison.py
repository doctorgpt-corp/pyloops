from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.workflow_contact_property_comparison_operator import WorkflowContactPropertyComparisonOperator

T = TypeVar("T", bound="WorkflowContactPropertyComparison")


@_attrs_define
class WorkflowContactPropertyComparison:
    """For Contact Updated triggers, the API validates `operator` against the selected contact property's type and the side
    of the comparison. The `was` comparison can use any operator supported by the selected property type. The `is`
    comparison uses the same operators, except number and boolean properties cannot use `empty`. String properties
    support `any`, `equal`, `not_equal`, `contains`, `not_contains`, `empty`, and `not_empty`. Number properties support
    `any`, `greater_than`, `less_than`, `numeric_equal`, `numeric_not_equal`, `empty`, and `not_empty`. Boolean
    properties support `any`, `true`, `false`, `empty`, and `not_empty`. Date properties support `any`, `empty`,
    `not_empty`, `after`, `before`, and `between`.

        Attributes:
            value (bool | float | str): When submitting trigger settings, the API checks both comparisons. String
                comparisons accept text, including an empty string. Numeric comparisons require a number or decimal text such as
                "2". Whole numbers must be within JavaScript’s safe integer range. Date comparisons accept a date (`YYYY-MM-DD`)
                or an ISO timestamp with a time zone. For `after` or `before`, you can send `2026-10-28`. The API returns the
                saved value as a string containing `{"date":"2026-10-28T00:00:00.000Z"}`. For `between`, send a JSON string such
                as `{"date":"2026-10-28","endDate":"2026-10-30"}`. The API returns a string with both dates in UTC, such as
                `{"date":"2026-10-28T00:00:00.000Z","endDate":"2026-10-30T00:00:00.000Z"}`. You can send the returned string
                back when updating the trigger. Operators such as `any`, `empty`, `true`, and `false` save an empty string for
                this field. Settings returned by the API may contain earlier formats.
            operator (WorkflowContactPropertyComparisonOperator): The comparison operator. It must be valid for the selected
                contact property's type and for the `is` or `was` side of the comparison. Number and boolean properties allow
                `empty` on `was`, but not on `is`.
    """

    value: bool | float | str
    operator: WorkflowContactPropertyComparisonOperator
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value: bool | float | str
        value = self.value

        operator = self.operator.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "operator": operator,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_value(data: object) -> bool | float | str:
            return cast(bool | float | str, data)

        value = _parse_value(d.pop("value"))

        operator = WorkflowContactPropertyComparisonOperator(d.pop("operator"))

        workflow_contact_property_comparison = cls(
            value=value,
            operator=operator,
        )

        workflow_contact_property_comparison.additional_properties = d
        return workflow_contact_property_comparison

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
