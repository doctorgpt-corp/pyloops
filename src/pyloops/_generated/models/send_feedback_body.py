from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SendFeedbackBody")


@_attrs_define
class SendFeedbackBody:
    """
    Attributes:
        details (str): The report. Include what you tried, the error text, and the result you expected.
        notify_when_available (bool | Unset): Set to `true` to ask Loops to email the user when the request ships. Only
            supported for requests made with an OAuth token. Ignored when the request uses an API key. Default is `false`.
    """

    details: str
    notify_when_available: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        details = self.details

        notify_when_available = self.notify_when_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "details": details,
            }
        )
        if notify_when_available is not UNSET:
            field_dict["notifyWhenAvailable"] = notify_when_available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        details = d.pop("details")

        notify_when_available = d.pop("notifyWhenAvailable", UNSET)

        send_feedback_body = cls(
            details=details,
            notify_when_available=notify_when_available,
        )

        send_feedback_body.additional_properties = d
        return send_feedback_body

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
