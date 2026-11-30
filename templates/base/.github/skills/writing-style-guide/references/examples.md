# Before-and-after examples

Rewrites from an Adobe Analytics review (OSMS-19034). Each one names the actor,
adds the missing context or makes the agreement explicit.

| Dense or unclear | Preferred |
| --- | --- |
| "The checked app code doesn't yet build visitor.details." | "The app doesn't build `visitor.details` yet." |
| "Adding the serialized string to applicable hits is part of this work." | "We will add market and prime status to the existing page and form events as part of this ticket." |
| "I propose canceled, matching the app." | "The app uses `Canceled`, so let's use the spelling `canceled` in reports." |
| "Free Trial → trial and Paid Prime → paid, keeping the others distinct." | "For Free Trial, we can use `trial`. For Paid Prime, we can use `paid`. We'll keep the other statuses separate." |
| "That is consistent with your finding." | "The app does not supply its own user-details string yet. We have not confirmed where the other-product values came from." |
| "I recommend classifications to support independent dimensions." | "Agreed—let's ask for classifications. They would let you select Market and Prime Status separately in reports." |
