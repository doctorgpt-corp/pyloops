from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SendFeedbackResponse")


@_attrs_define
class SendFeedbackResponse:
    """
    Attributes:
        message (str): A reply to show to the user.
        notify (bool): Whether Loops will email the user when the request ships. This is `false` if
            `notifyWhenAvailable` was not `true`, or if the request used an API key, because an API key has no user to
            email.
    """

    message: str
    notify: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        notify = self.notify

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "notify": notify,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        notify = d.pop("notify")

        send_feedback_response = cls(
            message=message,
            notify=notify,
        )

        send_feedback_response.additional_properties = d
        return send_feedback_response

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
