.. _validatedesign:

Validate Design
===============

The DryDock Validation API is a set of logic checks that must be passed before any information from the yamls will be
processed by Drydock. These checks are performed synchronously and will return a message list with a success or
failures for each check.

Formatting
----------

This document can be posted to the Drydock validatedesign to validate a set of documents::

    {
      rel : "design",
      href: "deckhand+https://{{deckhand_url}}/revisions/{{revision_id}}/rendered-documents",
      type: "application/x-yaml"
    }

v1.0
----

Validation Checks
-----------------

This checks are meant to check the business logic of documents send to the validatedesign API.

Rational Network Bond
^^^^^^^^^^^^^^^^^^^^^

This check insures that each NetworkLink has a rational bonding setup.
If the bonding mode is set to 'disabled' then it ensures that no other options are specified.
If the bonding mode it set to '802.3ad' then it ensures that the bonding up delay and the bonding down delay are both
greater then or equal to the mon rate.
If the bonding mode is set to active-backup or balanced-rr then it ensures that the bonding hash and the bonding
peer rate are both NOT defined.

Network Trunking rational
^^^^^^^^^^^^^^^^^^^^^^^^^

This check ensures that for each NetworkLink if the allowed networks are greater then 1 trunking mode is enabled. It
also make sure that if trunking mode is disabled then a default network is defined.

Storage partitioning
^^^^^^^^^^^^^^^^^^^^

This checks that for each storage device a partition list OR volume group is defined. Also for each partition list it
ensures that a file system and partition volume group are not defined in the same partition.

Unique Network Check
^^^^^^^^^^^^^^^^^^^^

This ensures that each network names appears at most once between all the NetworkLink allowed networks.

MTU Rational
^^^^^^^^^^^^

Ensures that the MTU for each network is equal or less than the MTU defined for the parent NetworkLink for that
network.
Ensures that each defined MTU is a rational size, say > 1400 and < 64000.

Storage Sizing
^^^^^^^^^^^^^^

Ensures that for a partitioned physical device or logical volumes in a volume group, if sizing is a percentage then
those percentages do not sum > 99% and have no negative values.

Boot Storage Rational
^^^^^^^^^^^^^^^^^^^^^

Ensures that root volume is defined and is at least 20GB and that boot volume is at least 1 GB.

No Duplicate IPs Check
^^^^^^^^^^^^^^^^^^^^^^

Ensures that the same IP is not assigned to multiple baremetal node definitions by checking each new IP against the
list of known IPs. If the IP is unique no error is thrown and the new IP will be added to the list to be checked
against in the future.

IP Locality Check
^^^^^^^^^^^^^^^^^

Ensures that each IP addresses assigned to a baremetal node is within the defined CIDR for the network. Also verifies
that the gateway IP for each static route of a network is within that network's CIDR.
